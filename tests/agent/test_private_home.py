"""Decision H6: a LibreOffice left running by one command or task never affects another."""

import asyncio
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from skill_agent.benchmarks.spreadsheetbench import DEFAULT_RECALC, SpreadsheetSession
from skill_agent.contracts import EnvironmentFault
from skill_agent.models import ModelResponse
from skill_agent.private_home import (PrivateHome, _marked_processes, check_recalculation, libreoffice_available,
                                      open_private_home)
from skill_agent.runtime import NoSkillPolicy, run_episode

FAKE_RECALC = "import sys, json\nprint(json.dumps({'status': 'success', 'total_errors': 0}))\n"
MAKE = ("python -c \"import openpyxl; w = openpyxl.Workbook(); s = w.active; s['A1'] = 2; s['A2'] = 3; "
        "s['A3'] = '=A1+A2'; w.save('output.xlsx')\"")
READ = "python -c \"import openpyxl; print(openpyxl.load_workbook('output.xlsx', data_only=True).active['A3'].value)\""


async def session_for(root, recalc_path):
    source = Path(root) / "source.xlsx"
    if importlib.util.find_spec("openpyxl"):
        from openpyxl import Workbook
        Workbook().save(source)
    else:
        source.write_bytes(b"not opened by these tests")
    session = await SpreadsheetSession(task={"task": "edit"}, input_path=source, artifact_path=None,
                                       artifact_relpath=None, python_executable=sys.executable,
                                       recalc_path=recalc_path).start()
    if DEFAULT_RECALC.is_file():  # The SpreadsheetBench skill is not stored in Git.
        await session.add_files({"recalc.py": DEFAULT_RECALC})
    return session


class EnvironmentFaultTests(unittest.IsolatedAsyncioTestCase):
    @unittest.skipUnless(importlib.util.find_spec("openpyxl"), "needs openpyxl")
    async def test_a_false_success_from_recalc_is_an_environment_fault(self):
        with tempfile.TemporaryDirectory() as temp:
            script = Path(temp) / "recalc.py"
            script.write_text(FAKE_RECALC)
            home = PrivateHome()
            try:
                with self.assertRaisesRegex(EnvironmentFault, "did not save.*success"):
                    await check_recalculation(home, sys.executable, script)
            finally:
                home.close()

    async def test_one_failed_check_gets_a_new_home_and_two_stop_the_run(self):
        homes = []

        async def check(home, *_):
            homes.append(home.path)
            if len(homes) != 2:
                raise EnvironmentFault("broken")
        with patch("skill_agent.private_home.check_recalculation", check):
            home = await open_private_home(sys.executable, "recalc.py")
            self.assertEqual(home.path, homes[1])
            self.assertFalse(homes[0].exists())
            home.close()
            with self.assertRaises(EnvironmentFault):
                await open_private_home(sys.executable, "recalc.py")
            self.assertEqual(len(homes), 4)
            self.assertFalse(any(path.exists() for path in homes))

    async def test_a_broken_environment_ends_the_episode_with_an_error_not_a_score(self):
        call = {"id": "1", "type": "function", "function": {"name": "shell", "arguments": json.dumps({"command": "x"})}}
        model, session = AsyncMock(), SimpleNamespace(close=AsyncMock(), collect=AsyncMock())
        model.complete.return_value = ModelResponse({"role": "assistant", "content": None, "tool_calls": [call]}, {}, {})
        tool = AsyncMock(definition={"type": "function", "function": {"name": "shell"}})
        tool.execute.side_effect = EnvironmentFault("broken")
        session.tools, session.prompt = {"shell": tool}, "task"
        with self.assertRaises(EnvironmentFault):
            await run_episode(model=model, session=session, skill_context=None, system_prompt="s",
                              policy=NoSkillPolicy(), max_calls=3, timeout_seconds=10)
        session.close.assert_awaited_once()

    async def test_without_libreoffice_nothing_changes(self):
        with tempfile.TemporaryDirectory() as temp:
            session = await session_for(temp, None)
            self.assertIsNone(session.home)
            await session.close()


@unittest.skipUnless(sys.platform == "linux", "leftover processes are found through /proc")
class LeftoverProcessTests(unittest.IsolatedAsyncioTestCase):
    async def test_leftovers_are_stopped_after_each_command_and_others_are_untouched(self):
        other = subprocess.Popen(["sleep", "30"])
        other_home = PrivateHome()
        neighbour = subprocess.Popen(["sleep", "30"], env=other_home.apply(dict(os.environ)))
        try:
            with tempfile.TemporaryDirectory() as temp:
                session = await session_for(temp, None)
                session.home = PrivateHome()
                path = session.home.path
                # Its own session: killing the command's process group would miss this one.
                result = await session.tools["shell"].execute(
                    {"command": "setsid sleep 30 >/dev/null 2>&1 & echo $HOME"})
                self.assertEqual(result["output"].strip(), "~")
                self.assertEqual(_marked_processes(path), [])
                await session.close()
                self.assertFalse(path.exists())
            self.assertIsNone(other.poll())
            self.assertIsNone(neighbour.poll())
        finally:
            other.kill()
            other.wait()
            other_home.close()
            neighbour.wait()

    async def test_leftovers_of_a_command_that_times_out_are_stopped(self):
        with tempfile.TemporaryDirectory() as temp:
            session = await session_for(temp, None)
            session.home, session.command_timeout = PrivateHome(), .5
            try:
                with self.assertRaises((TimeoutError, asyncio.TimeoutError)):
                    await session.tools["shell"].execute({"command": "setsid sleep 30 >/dev/null 2>&1 & sleep 30"})
                self.assertEqual(_marked_processes(session.home.path), [])
            finally:
                await session.close()


@unittest.skipUnless(libreoffice_available() and DEFAULT_RECALC.is_file(), "needs LibreOffice and the skill's recalc.py")
class RealLibreOfficeTests(unittest.IsolatedAsyncioTestCase):
    # What the workers of SpreadsheetBench tasks 15387 and 57354 did in the first held-out run.
    STUCK = ("python -c \"import subprocess\ntry: subprocess.run(['libreoffice', '--headless', '--calc', "
             "'input.xlsx'], capture_output=True, timeout=3)\nexcept subprocess.TimeoutExpired: print('timed out')\"")

    async def value_after_recalc(self, session):
        await session.tools["shell"].execute({"command": MAKE})
        said = await session.tools["shell"].execute({"command": "python recalc.py output.xlsx 30"})
        read = await session.tools["shell"].execute({"command": READ})
        return json.loads(said["output"])["status"], read["output"].strip()

    async def test_the_old_shared_profile_fails_silently(self):
        """The fault itself, in a throwaway home without the cleanup, so the next test means something."""
        with tempfile.TemporaryDirectory() as temp:
            session = await session_for(temp, DEFAULT_RECALC)
            try:
                with patch.object(session.home, "stop_leftovers"):
                    result = await session.tools["shell"].execute({"command": self.STUCK})
                    self.assertIn("timed out", result["output"])
                    self.assertEqual(await self.value_after_recalc(session), ("success", "None"))
            finally:
                await session.close()

    async def test_a_stuck_libreoffice_harms_neither_its_own_task_nor_the_next(self):
        with tempfile.TemporaryDirectory() as temp:
            first = await session_for(temp, DEFAULT_RECALC)
            second = await session_for(temp, DEFAULT_RECALC)
            try:
                self.assertNotEqual(first.home.path, second.home.path)
                result = await first.tools["shell"].execute({"command": self.STUCK})
                self.assertIn("timed out", result["output"])
                self.assertEqual(await self.value_after_recalc(first), ("success", "5"))
                self.assertEqual(await self.value_after_recalc(second), ("success", "5"))
                # A worker that overwrites its macro (seen on 16 Dec) changes only its own copy.
                await first.tools["shell"].execute({"command": "find ~ -name Module1.xba -exec sh -c 'echo x > {}' \\;"})
                self.assertEqual(await self.value_after_recalc(second), ("success", "5"))
            finally:
                await first.close()
                await second.close()


if __name__ == "__main__":
    unittest.main()

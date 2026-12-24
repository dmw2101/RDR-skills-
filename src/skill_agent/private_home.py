"""A task's own home and /tmp, so nothing a worker leaves behind can affect other tasks (decision H6)."""

import asyncio
import os
import shutil
import signal
import sys
import tempfile
import time
from pathlib import Path

from .contracts import EnvironmentFault

MARKER = "SKILL_AGENT_PRIVATE_HOME"
RECALC_VALUE = 5


def _marked_processes(home, proc=Path("/proc")):
    """This user's live processes started with this home; other processes are never returned."""
    wanted, found = os.fsencode(f"{MARKER}={home}"), []
    for entry in proc.iterdir():
        if not entry.name.isdigit() or int(entry.name) == os.getpid():
            continue
        try:
            if wanted in (entry / "environ").read_bytes().split(b"\0"):
                found.append(int(entry.name))
        except OSError:  # Ended meanwhile, or another user's process.
            continue
    return found


def private_tmp_available():
    return sys.platform == "linux" and shutil.which("bwrap") is not None


class PrivateHome:
    """HOME and /tmp for one task's commands. LibreOffice keeps its profile, macros and lock under HOME."""

    def __init__(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="skill-agent-home-", ignore_cleanup_errors=True)
        root = Path(self.temporary.name)
        self.path, self.tmp = root / "home", root / "tmp"
        self.path.mkdir()
        self.tmp.mkdir()

    def wrap(self, args, directory):
        """The same command, seeing this task's empty /tmp in place of the shared one.

        Task folders live below the shared /tmp, so this task's own two are put back at their usual paths.
        """
        if not private_tmp_available():
            return list(args)
        bind = [part for source, target in ((self.tmp, "/tmp"), (directory, directory), (self.path, self.path))
                for part in ("--bind", str(source), str(target))]
        return ["bwrap", "--dev-bind", "/", "/", *bind, "--chdir", str(directory), "--", *map(str, args)]

    def apply(self, environment):
        for name in ("XDG_CONFIG_HOME", "XDG_CACHE_HOME", "XDG_DATA_HOME", "XDG_STATE_HOME"):
            environment.pop(name, None)
        environment.update({"HOME": str(self.path), MARKER: str(self.path)})
        return environment

    def stop_leftovers(self, wait_seconds=5):
        """Kill everything still running from this task, including processes in their own session."""
        if not Path("/proc").is_dir():
            return
        deadline = time.monotonic() + wait_seconds
        while pids := _marked_processes(self.path):
            for pid in pids:
                try:
                    os.kill(pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            if time.monotonic() > deadline:
                raise EnvironmentFault(f"processes left by a task could not be stopped: {pids}")
            time.sleep(.02)

    def close(self):
        try:
            self.stop_leftovers()
        finally:
            self.temporary.cleanup()


def libreoffice_available():
    return os.name == "posix" and shutil.which("soffice") is not None


async def check_recalculation(home, python_executable, recalc_path, timeout=60):
    """Recalculate a tiny workbook and read the value back: recalc.py's own "success" is not proof.

    The first LibreOffice start in a new home also creates its profile and the recalculation macro.
    """
    from openpyxl import Workbook, load_workbook
    from .pdf_session import command_environment, process

    with tempfile.TemporaryDirectory(prefix="skill-agent-recalc-check-") as directory:
        path = Path(directory) / "check.xlsx"
        workbook = Workbook()
        workbook.active["A1"], workbook.active["A2"], workbook.active["A3"] = 2, 3, "=A1+A2"
        workbook.save(path)
        try:
            _, output = await process(*home.wrap((python_executable, recalc_path, path, "30"), directory),
                                      timeout=timeout, cwd=directory,
                                      env=home.apply(command_environment(python_executable)))
        except (TimeoutError, asyncio.TimeoutError):
            output = f"no answer within {timeout} seconds"
        finally:
            home.stop_leftovers()
        saved = load_workbook(path, data_only=True)
        value = saved.active["A3"].value
        saved.close()
    if value != RECALC_VALUE:
        raise EnvironmentFault("LibreOffice did not save a recalculated value (expected "
                               f"{RECALC_VALUE}, found {value!r}). recalc.py said: {output.strip()[-300:]}")


async def open_private_home(python_executable, recalc_path, attempts=2):
    """A new home whose LibreOffice is known to work; stops the run if two fresh ones in a row do not."""
    for attempt in range(attempts):
        home = PrivateHome()
        try:
            await check_recalculation(home, python_executable, recalc_path)
            return home
        except BaseException as exc:
            home.close()
            if not isinstance(exc, EnvironmentFault) or attempt == attempts - 1:
                raise

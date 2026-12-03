"""Replaceable sources of Markdown, independent of any tree implementation."""

import asyncio
from pathlib import Path

from .contracts import ResolveSkillRequest, ResolvedSkill, source_fingerprint
from .http import json_request
from .storage import read_json


class HttpSkillResolver:
    def __init__(self, base_url, *, timeout=30):
        self.url = base_url.rstrip("/") + "/v1/resolve"
        self.timeout = timeout

    async def resolve(self, request: ResolveSkillRequest) -> ResolvedSkill:
        data = await asyncio.to_thread(json_request, self.url, request.to_dict(), timeout=self.timeout)
        result = ResolvedSkill(**data)
        if result.artifact_id != request.artifact_id:
            raise ValueError("skill service returned a different artifact")
        return result


class StaticSkillResolver:
    def __init__(self, skill_id, artifact_id, markdown, *, empty=False):
        self.skill_id, self.artifact_id = skill_id, artifact_id
        self.markdown = markdown
        self.empty = empty

    async def resolve(self, request):
        if request.skill_id != self.skill_id or request.artifact_id != self.artifact_id:
            raise ValueError("unknown static skill snapshot")
        return ResolvedSkill(
            "" if self.empty else self.markdown, self.artifact_id,
            source_fingerprint(self.markdown), "static-v1",
            {"condition": "none" if self.empty else "full"},
        )


def static_skill_from_files(skill_id, receipt, markdown_path):
    """Load a preloaded skill whose receipt is minted when its build finishes."""
    snapshot = read_json(receipt)
    markdown = Path(markdown_path).read_bytes().decode("utf-8")
    return StaticSkillResolver(skill_id, snapshot["artifact_id"], markdown)

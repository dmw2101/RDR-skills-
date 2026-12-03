"""SpreadsheetBench-Verified failure inspection and official rescoring hooks."""

import asyncio
import tempfile
from pathlib import Path

from ..records import episode_key


class SpreadsheetBenchHooks:
    benchmark = "SpreadsheetBench-Verified workbook editing"
    rescore_description = (
        " For an actual worker answer, pass its artifact_path object. To validate a corrected workbook, "
        "use inspect_shell to create output.xlsx in the fresh task folder, then call rescore with "
        '{"use_inspection_output": true}.'
    )

    def __init__(self, adapter):
        self.adapter = adapter
        self.inspections = {}

    def outcomes(self, records, output_dir):
        scored = self.adapter.score(records, output_dir)
        passed = {(row["task_id"], row["condition"], row["replicate"]): row["numerator"] == 1
                  for row in scored["document_metrics"]
                  if row["metric"] == "spreadsheetbench_exact_task"}
        return {episode_key(record): passed.get(
            (record["task_id"], record["condition"], record["replicate"]), False
        ) for record in records}

    def ground_truth(self, task):
        entry = self.adapter.entries[task["id"]]
        from openpyxl import load_workbook
        workbook = load_workbook(entry["gold_path"], data_only=True, read_only=True)
        result = {"answer_position": entry["answer_position"], "cells": []}
        try:
            limit = 120
            for sheet_name, cell_range in self.adapter._answer_ranges(task):
                if sheet_name is None:
                    sheet_name = workbook.sheetnames[0]
                if sheet_name not in workbook.sheetnames:
                    result["cells"].append({"sheet": sheet_name, "error": "worksheet missing"})
                    continue
                for address in self.adapter.official.generate_cell_names(cell_range):
                    result["cells"].append({
                        "sheet": sheet_name, "cell": address,
                        "value": self.adapter._json_value(workbook[sheet_name][address].value),
                    })
                    if len(result["cells"]) >= limit:
                        result["truncated"] = True
                        return result
            return result
        finally:
            workbook.close()

    async def rescore(self, task, prediction):
        if not isinstance(prediction, dict):
            raise ValueError("spreadsheet rescore prediction must be an object")
        candidate = dict(prediction)
        if candidate.pop("use_inspection_output", False):
            inspection = self.inspections.get(task["id"])
            if inspection is None or inspection.directory is None:
                return {"passed": False, "message": "no active inspection output.xlsx"}
            candidate = {"artifact_path": str((inspection.directory / "output.xlsx").resolve())}
        if not isinstance(candidate.get("artifact_path"), str) and not candidate.get("artifact_relpath"):
            raise ValueError("rescore needs artifact_path or use_inspection_output=true")
        record = {"task_id": task["id"], "condition": "reduced", "replicate": 0,
                  "status": "completed", "prediction": candidate}
        with tempfile.TemporaryDirectory(prefix="spreadsheetbench-rescore-") as temporary:
            scored = await asyncio.to_thread(self.adapter.score, [record], temporary)
        detail = scored["details"][0]
        result = detail["official_evaluation"]
        return {
            "passed": bool(detail["effective_success"]),
            "message": result.get("message", ""),
            "mismatches": detail.get("first_mismatches", []),
        }

    @staticmethod
    def failure_summary(result):
        return {
            "passed": result.get("passed", False),
            "message": result.get("message", ""),
            "first_mismatches": result.get("mismatches", [])[:12],
        }

    async def open_inspection(self, task):
        session = await self.adapter.open_inspection(task)
        self.inspections[task["id"]] = session
        return session

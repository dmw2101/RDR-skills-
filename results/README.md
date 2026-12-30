# Results

MCRDR learns conditional rules one task at a time. Trace2Skill collects traces with the original skill, then merges patches into one skill file. The base arm uses the original skill unchanged.

Each method learned once. The finished rules or skill file were then tested three times on the same unseen tasks, with test seeds 42, 43 and 44. Scores are tasks fully correct.

## VAREX (149 test documents)

| Arm | Seed 42 | Seed 43 | Seed 44 | Average |
|---|---|---|---|---|
| Base skill | 92 | 95 | 90 | 92.3 (62.0%) |
| Trace2Skill | 125 | 127 | 129 | 127.0 (85.2%) |
| MCRDR | 126 | 127 | 127 | 126.7 (85.0%) |

MCRDR and Trace2Skill are tied, and both are far ahead of the base skill. [Full VAREX results](varex/README.md)

## ALFWorld (180 test games)

| Arm | Seed 42 | Seed 43 | Seed 44 | Average |
|---|---|---|---|---|
| Base skill | 120 | 121 | 116 | 119.0 (66.1%) |
| Trace2Skill | 135 | 133 | 139 | 135.7 (75.4%) |
| MCRDR | 144 | 144 | 142 | 143.3 (79.6%) |

MCRDR won the most games on all three seeds. [Full ALFWorld results](alfworld/README.md)

## SpreadsheetBench

Provisional: 200 test tasks, one seed, no base score, and a smaller 65k context window. A rerun of all three arms is planned.

| Arm | As submitted | After recalculation |
|---|---|---|
| Trace2Skill | 63/200 | 63/200 |
| MCRDR | 52/200 | 63/200 |

[Details](../experiments/results/by-benchmark/README.md#spreadsheetbench-verified)

## Files

| File | What it holds |
|---|---|
| [summary.csv](summary.csv) | One row per VAREX and ALFWorld test run: score, tokens, calls, time and its folder on the server |
| [varex/](varex/README.md) | VAREX tables, and scores for every document |
| [alfworld/](alfworld/README.md) | ALFWorld tables, scores for every game, and the rules MCRDR learned |
| [Older archive](../experiments/results/by-benchmark/README.md) | Settings, learning logs, earlier runs and SpreadsheetBench |

Models: Worker Qwen3.5-4B, inspector and merge author Qwen3.8-27B-INT4, judge Jev 1.14.0 (MCRDR only at test time).

## Limits

- Each method has one learning run per benchmark. The seeds measure variation in testing, not in learning.
- Full transcripts and model outputs stay on the GPU server. Each benchmark page lists the folders.

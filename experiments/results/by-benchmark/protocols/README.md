# Run configurations

These are historical snapshots. Paths use placeholders for the repository, account home and model cache owner. Hashes refer to originals on the node. Dataset files, secrets, model checkpoints and snapshot receipts stay there.

| Run | Worker | Learned condition judge | Evaluation |
|---|---|---|---|
| [VAREX](results/varex-trace2skill-full-150/) | Qwen3.5-4B, thinking observed in traces | Jev 1.14.0 | Seed 43, 30 calls, 30 minutes |
| [SpreadsheetBench](spreadsheetbench/) | Qwen3.5-4B, thinking disabled | Qwen3.5-4B, separate judge settings | Seed 42, 100 calls, no sheet deadline |
| [ALFWorld](alfworld/paired-s42/) | Qwen3.5-4B, thinking disabled | Qwen3.5-4B | Seed 42, 50 actions |

SpreadsheetBench used the shared 27B failure inspector. The first MCRDR attempt with worker thinking enabled was superseded. Trace2Skill used larger output budgets during merge recovery. See the [matched runner and recovery code](../../../spreadsheetbench/learning-s42/trace2skill-matched/), [held-out code](../../../spreadsheetbench/evaluation-heldout-200-s42-no-sheet-deadline/) and [ALFWorld runner](../../../alfworld/paired-s42/).

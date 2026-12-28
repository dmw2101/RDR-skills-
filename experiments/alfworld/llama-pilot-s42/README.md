# ALFWorld Llama diagnostics

This is a training-only pilot. It cannot create rules, evolve a skill or evaluate held-out games. The [selection and settings](manifest.json) were frozen before launch. It requires the saved Llama training run, ALFWorld environment, the original worker and inspector servers and the configured Jev account on the GPU node. Run bash pilot.sh prepare to check connectivity and freeze a selection in an empty pilot workspace. Run bash pilot.sh to execute or resume the serial job. The script checks its manifest and resumes only missing records.

Seed 42 samples three training games per task family in sorted family order. Games then run in the original order. All workers start with the original skill and saved system message. The first request digest must match A. Every worker has 50 moves and 1,800 seconds per game. Inspector limits are 30 calls and 1,800 seconds per trace.

| Arm | Worker | Temperature | Top p | Presence penalty | Output |
|---|---|---:|---:|---:|---|
| A | Llama 3.2 3B BF16, saved original trace | 1.0 | 0.95 | 1.5 | Free generation |
| B | Llama 3.2 3B BF16 | 0.2 | 0.9 | 0 | Free generation |
| C | Llama 3.2 3B BF16 | 0.2 | 0.9 | 0 | Admissible action only |
| D | Llama 3.1 8B AWQ | 0.2 | 0.9 | 0 | Admissible action only |

Top k stays at 20. The simulator supplies the legal choices for C and D on each turn. The decoder emits only the action tag pair. This suppresses free-form planning even though the original skill asks for it. D differs from C in model version, size, precision and chat template. A to B changes several sampling settings together.

The ten inspector cases are original failed MCRDR traces among the 18 selected games. Sample one failure per available family then fill from the remainder without replacement. Recreate the earlier tree version and prior examples available to that game. Compare the first recorded diagnosis to the new 8B inspection with lower sampling, a dedicated ALFWorld prompt, required tool calls, nested argument schemas and Jev. Eligibility still requires a successful simulator rescore and a skill attribution. This combined intervention cannot isolate individual changes.

The node stores per-attempt records, timing.jsonl, progress.json and summary.json. These small paired samples are diagnostics. The results of this pilot cannot be treated as held-out scores.
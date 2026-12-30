# VAREX results

150 learning documents, 149 separate test documents with 1,131 fields. Worker Qwen3.5-4B, inspector and merge author Qwen3.8-27B-INT4, judge Jev 1.14.0 (MCRDR only at test time).

## All three seeds combined

| Arm | Docs correct (average) | Fields correct (average) | Learning-set score | Learning tokens (in / out) | Learning time | Input tokens per doc | Output tokens per doc | Model calls per doc | Seconds per doc (mean / median) |
|---|---|---|---|---|---|---|---|---|---|
| Base skill | 92.3/149 (62.0%) | 975.0/1131 (86.2%) | 95/150* | — | — | 97.1k | 3.57k | 12.8 | 85.0 / 58.4 |
| Trace2Skill | **127.0/149 (85.2%)** | 1075.3/1131 (95.1%) | 95/150* | ~25.2M / ~1.55M† | 16h 05m | 112k | 3.26k | 11.0 | 78.0 / 54.8 |
| MCRDR | 126.7/149 (85.0%) | 1069.7/1131 (94.6%) | 125/150 | 24.3M / 1.07M | 9h 07m | 95.8k (worker 85.2k + judge 10.6k) | 3.98k | 10.9 | 75.9 / 56.9 |

\* The original skill's score on the learning documents. Trace2Skill collects its traces with that skill. MCRDR's 125 was scored while its rules were still being learned. Retested afterwards on the same learning documents, MCRDR's final rules got 132/150 and Trace2Skill's final skill 127/150.

† The merge part is an estimate.

- Scores and fields are averages of the three seeds. The median covers all 447 test attempts.
- Token columns include Jev. Model calls count the worker only.

## Each seed

| Seed | Arm | Docs correct | Fields correct | Input tokens per doc | Output tokens per doc | Model calls per doc | Seconds per doc (mean / median) |
|---|---|---|---|---|---|---|---|
| 42 | Base skill | 92/149 (61.7%) | 966/1131 (85.4%) | 87.9k | 3.56k | 12.4 | 85.1 / 59.7 |
| 42 | Trace2Skill | 125/149 (83.9%) | 1070/1131 (94.6%) | 108k | 3.11k | 10.8 | 74.3 / 57.0 |
| 42 | MCRDR | 126/149 (84.6%) | 1054/1131 (93.2%) | 100k | 3.96k | 11.2 | 75.7 / 59.0 |
| 43 | Base skill | 95/149 (63.8%) | 969/1131 (85.7%) | 95.0k | 3.39k | 12.8 | 80.5 / 58.4 |
| 43 | Trace2Skill | 127/149 (85.2%) | 1080/1131 (95.5%) | 106k | 3.22k | 10.7 | 76.8 / 54.5 |
| 43 | MCRDR | 127/149 (85.2%) | 1094/1131 (96.7%) | 89.1k | 3.88k | 10.4 | 73.3 / 54.5 |
| 44 | Base skill | 90/149 (60.4%) | 990/1131 (87.5%) | 108k | 3.77k | 13.1 | 89.5 / 55.0 |
| 44 | Trace2Skill | 129/149 (86.6%) | 1076/1131 (95.1%) | 121k | 3.45k | 11.5 | 83.0 / 52.4 |
| 44 | MCRDR | 127/149 (85.2%) | 1061/1131 (93.8%) | 97.9k | 4.10k | 11.0 | 78.6 / 55.1 |

## Files

- [scores-by-document.csv](scores-by-document.csv): one row per document, 1 for fully correct and 0 for not, for each arm and seed.
- [all-runs.csv](all-runs.csv): one row per attempt, with fields correct, status, tokens and time.

## Notes

- **Which Trace2Skill run:** this is the rerun. An earlier run scored 121/149 on seed 43 after its final merge failed. It is replaced here and kept only in the older archive.
- **Base runs:** these are about a month older than the others. Test documents, skill and worker settings match, but the code version may differ.
- **Attempts without a usable answer:** base seed 44, MCRDR seed 42 and Trace2Skill seed 42 each had one. Other attempts ran out of time or model calls. All stay in the 149.
- **Seed 42** was also the learning seed. No test document was used for learning.
- **Skill file not included:** the learned Trace2Skill file is a modified copy of a proprietary Anthropic skill, so it stays on the server.

## Where the full runs are

| Seed | Arm | Folder on the GPU server, under `~/RDR-skills-/experiments/` |
|---|---|---|
| 42 | Base skill | `results/test149-full` |
| 42 | Trace2Skill | `varex-seed42/heldout/varex-trace2skill-s42` |
| 42 | MCRDR | `varex-seed42/heldout/varex-mcrdr-s42` |
| 43 | Base skill | `results/test149-full-s43` |
| 43 | Trace2Skill | `varex/t2s-shared-s42/heldout/trace2skill-s43` |
| 43 | MCRDR | `results/varex-trace2skill-full-150/mcrdr-source-only/evaluation-s43` |
| 44 | Base skill | `results/test149-full-s44` |
| 44 | Trace2Skill | `seed-repeats-s43-s44/heldout/varex-trace2skill-s44` |
| 44 | MCRDR | `seed-repeats-s43-s44/heldout/varex-mcrdr-s44` |

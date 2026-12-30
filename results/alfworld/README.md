# ALFWorld results

144 learning games and 180 separate test games. Worker Qwen3.5-4B, inspector and merge author Qwen3.8-27B-INT4, judge Jev 1.14.0 (MCRDR only at test time).

## All three seeds combined

| Arm | Games won (average) | Learning-set score | Learning tokens (in / out) | Learning time | Input tokens per game | Output tokens per game | Model calls per game | Seconds per game (mean / median) |
|---|---|---|---|---|---|---|---|---|
| Base skill | 119.0/180 (66.1%) | 89/144* | — | — | 214k | 1.08k | 29.6 | 29.4 / 24.5 |
| Trace2Skill | 135.7/180 (75.4%) | 89/144* | 43.1M / 0.99M + merge† | 13h 22m | 186k | 0.81k | 24.9 | 22.5 / 19.1 |
| MCRDR | **143.3/180 (79.6%)** | 107/144 | 31.5M / 0.82M | 8h 38m | 152k (worker 148k + judge 3.5k) | 1.08k | 22.3 | 20.3 / 14.7 |

\* The original skill's score on the learning games. Trace2Skill collects its traces with that skill. MCRDR's 107 was scored while its rules were still being learned.

† Merge tokens were not found in the logs, so the true total is higher. The learning time includes the merge.

- Wins are averages of the three seeds. The median covers all 540 test attempts.
- Token columns include Jev. Model calls count the worker only.

## Each seed

| Seed | Arm | Games won | Input tokens per game | Output tokens per game | Model calls per game | Seconds per game (mean / median) |
|---|---|---|---|---|---|---|
| 42 | Base skill | 120/180 (66.7%) | 207k | 1.06k | 29.0 | 29.0 / 23.7 |
| 42 | Trace2Skill | 135/180 (75.0%) | 187k | 0.81k | 24.6 | 22.8 / 19.0 |
| 42 | MCRDR | 144/180 (80.0%) | 151k | 1.04k | 22.2 | 19.5 / 15.0 |
| 43 | Base skill | 121/180 (67.2%) | 222k | 1.10k | 30.7 | 29.8 / 24.6 |
| 43 | Trace2Skill | 133/180 (73.9%) | 186k | 0.80k | 25.1 | 22.3 / 19.1 |
| 43 | MCRDR | 144/180 (80.0%) | 150k | 1.06k | 22.1 | 19.5 / 14.3 |
| 44 | Base skill | 116/180 (64.4%) | 212k | 1.08k | 29.0 | 29.3 / 24.9 |
| 44 | Trace2Skill | 139/180 (77.2%) | 185k | 0.81k | 25.0 | 22.5 / 20.0 |
| 44 | MCRDR | 142/180 (78.9%) | 155k | 1.14k | 22.6 | 21.8 / 14.7 |

## Files

- [learned-rules.md](learned-rules.md): the 12 rules MCRDR learned, in plain text.
- [Trace2Skill's learned skill](../../experiments/results/by-benchmark/alfworld/room-disjoint-144-180-jev-s42/trace2skill/SKILL.md)
- [scores-by-game.csv](scores-by-game.csv): one row per game, 1 for won and 0 for lost, for each arm and seed.
- [all-runs.csv](all-runs.csv): one row per attempt, with status, tokens and time.
- [Settings, learning log and tree](../../experiments/results/by-benchmark/alfworld/room-disjoint-144-180-jev-s42/README.md)

## Notes

- **Custom split:** learning and test games both come from ALFWorld's official training set and share no rooms. This is not the official unseen test set.
- **Older, smaller run:** with 39 learning games and a different set of 134 test games, the scores were base 107, MCRDR 108 and Trace2Skill 118. It is not comparable with the tables above.
- **Llama runs:** a run with a Llama 3.2 3B worker stopped before testing, so it has no test scores.

## Where the full runs are

| Seed | Arm | Folder on the GPU server, under `~/RDR-skills-/experiments/` |
|---|---|---|
| 42 | Base skill | `alfworld/room-disjoint-144-180-jev-s42/heldout/base` |
| 42 | Trace2Skill | `alfworld/room-disjoint-144-180-jev-s42/heldout/trace2skill` |
| 42 | MCRDR | `alfworld/room-disjoint-144-180-jev-s42/heldout/mcrdr` |
| 43 | Base skill | `seed-repeats-s43-s44/heldout/alfworld-base-s43` |
| 43 | Trace2Skill | `seed-repeats-s43-s44/heldout/alfworld-trace2skill-s43` |
| 43 | MCRDR | `seed-repeats-s43-s44/heldout/alfworld-mcrdr-s43` |
| 44 | Base skill | `seed-repeats-s43-s44/heldout/alfworld-base-s44` |
| 44 | Trace2Skill | `seed-repeats-s43-s44/heldout/alfworld-trace2skill-s44` |
| 44 | MCRDR | `seed-repeats-s43-s44/heldout/alfworld-mcrdr-s44` |

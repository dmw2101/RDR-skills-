# Benchmark results (detailed archive)

**For the current three-seed results, start at [results/](../../../results/README.md).** This folder keeps settings, learning logs and earlier single-seed runs.

[All final metrics](summary.csv) · [Timing breakdown](timings.csv) · [Scorer and artifact versions](versions.json)

Each score counts fully correct tasks over all assigned tasks, including unanswered attempts. Each row below is one evaluation seed. These are our local adaptations of the methods. The two SpreadsheetBench rows use the same model outputs.

| Evaluation | Seed | MCRDR | Trace2Skill | MCRDR only | Trace2Skill only | Both | Neither |
|---|---:|---:|---:|---:|---:|---:|---:|
| [VAREX, first Trace2Skill run (superseded: its merge failed)](varex/final-150-learning-149-evaluation-s43/paired.csv) | 43 | 127/149 (85.2%) | 121/149 (81.2%) | 17 | 11 | 110 | 11 |
| [VAREX, Trace2Skill rerun](../../../results/varex/README.md) | 43 | 127/149 (85.2%) | 127/149 (85.2%) | 11 | 11 | 116 | 11 |
| [SpreadsheetBench as submitted](spreadsheetbench/heldout-200-seed-42/paired.csv) | 42 | 52/200 (26.0%) | 63/200 (31.5%) | 22 | 33 | 30 | 115 |
| [SpreadsheetBench after recalculation](spreadsheetbench/heldout-200-seed-42/summary.json) | 42 | 63/200 (31.5%) | 63/200 (31.5%) | 26 | 26 | 37 | 111 |
| [ALFWorld Qwen](alfworld/room-disjoint-144-180-jev-s42/paired.csv) | 42 | 144/180 (80.0%) | 135/180 (75.0%) | 29 | 20 | 115 | 16 |

## ALFWorld

The [Qwen run](alfworld/room-disjoint-144-180-jev-s42/) used 144 learning games and 180 held-out games with disjoint rooms. Base won 120/180. The [Llama run](alfworld/llama-144-180-jev-s42/) completed learning only. Its 5/144 wins per arm are excluded from the evaluation table.

## VAREX

This section describes the first Trace2Skill run, which scored 121 and has been superseded. The [current results](../../../results/varex/README.md) use the rerun, which scored 127 on the same seed.

The 149 evaluation documents are disjoint from the 150 learning documents. They include 30 dev documents (25 MCRDR passes, 20 Trace2Skill passes) and 119 others (102 and 101). Normalized field exact match on the full evaluation set was 96.73% and 92.93%, respectively. Paired rows show each document's matched fields and total fields. Trace2Skill used the first surviving patch after its final merge failed. The comparison therefore covers that fallback artifact.

[Learning and final training recheck](varex/final-150-learning-149-evaluation-s43/learning.csv) · [Earlier baselines, pilots, dev runs and seed sweeps](varex/historical.csv)

The historical CSV uses the seed recorded in each manifest. The run marked superseded is retained for audit. The earlier learned trees and baselines use different protocols from the final comparison.

## SpreadsheetBench-Verified

We learned on 200 sheets and evaluated on a separate 200. The original run used the final recovered Trace2Skill skill and MCRDR tree v157. The worker had a 100-call limit and no per-sheet deadline. The base-only run stopped before completion and is excluded.

For the second scoring pass, we recalculated copies of every saved workbook using the same recalc.py with a fresh LibreOffice profile per workbook. We then ran the pinned official scorer on all 200 tasks per method. Missing workbooks (11 MCRDR, 15 Trace2Skill) stayed in the denominator. MCRDR gained 11 passes. Neither method lost a pass. This measures final recalculation on existing outputs. It cannot resolve the effects of earlier tool failures on worker decisions.

[Learning by sheet](spreadsheetbench/learning-200-seed-42/learning.csv) · [Tree checkpoints](spreadsheetbench/learning-200-seed-42/tree-versions.csv) · [Rescoring script](spreadsheetbench/heldout-200-seed-42/rescore_isolated.py)

## Interpreting the data

- Learning rows compare the changing MCRDR tree with the frozen base skill used for Trace2Skill trace collection. Only the evaluation rows compare the finished artifacts on unseen tasks.
- The CSV reports accuracy as a fraction. A blank metric means it was omitted or does not apply. The VAREX subsets partition the 149 documents.
- VAREX logged totals include the final training recheck. SpreadsheetBench totals exclude evaluation and include 71 h 51 min 23 s for MCRDR and 75 h 00 min 54 s for Trace2Skill. The latter combines the initial attempt and merge recovery, excluding idle time between launches. Component rows overlap the totals.
- The GPU archive at this same path links to original score files, logs, skills, workbooks and generated trees. See `node-index.md` there for navigation. Git contains compact tables, version identifiers and the rescoring script. Raw predictions, workbooks, licensed materials and logs remain on the node.

## Experiment records

[Run settings and scripts](protocols/README.md) · [ALFWorld learning and incomplete held-out snapshot](alfworld/seed-42/README.md)

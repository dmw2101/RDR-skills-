# Qwen ALFWorld, seed 42

The custom split draws 144 learning games and 180 held-out games from ALFWorld train with no shared room layouts. Each of six families contributes 24 learning and 30 held-out games. This differs from the official unseen split. The worker was Qwen3.5 4B, the inspector and updater were Qwen3.8 27B INT4, and Jev 1.14.0 judged conditions.

During [learning](learning.csv) the online worker won 107 games and the fixed base won 89. MCRDR kept 12 rules. Trace2Skill generated 29 drafts and merged them into six intermediate patches then one final patch. Nine of ten edits applied. Both methods used the same rule-oriented inspector. There was no prior-success worker replay.

| [Held-out results](paired.csv) | Wins | Rate |
|---|---:|---:|
| Base | 120/180 | 66.7% |
| MCRDR | 144/180 | 80.0% |
| Trace2Skill | 135/180 | 75.0% |

MCRDR alone won 29 games and Trace2Skill alone won 20 in that paired comparison. Both won 115 and neither won 16. All 540 episodes completed.

[Settings](settings.json) · [Counts and checksums](summary.json) · [Times](timing.json) · [Tree](mcrdr/tree.json) · [Learned guidance](mcrdr/guidance.json) · [Updated skill](trace2skill/SKILL.md)

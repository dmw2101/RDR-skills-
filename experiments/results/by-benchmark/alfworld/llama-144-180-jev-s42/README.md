# Llama ALFWorld, seed 42 — learning only

Both workers won 5/144 training games. This used the same room-disjoint split as the [Qwen run](../room-disjoint-144-180-jev-s42/). The worker was Llama 3.2 3B BF16. The inspector and updater were Llama 3.1 8B AWQ. Jev 1.14.0 judged conditions.

The MCRDR inspector made 140 attempts on 139 failures, including one retry. There were 22 completed diagnoses, 65 failures without a diagnosis and 53 exhausted call budgets. Both proposed conditions failed on the source context so the tree stayed root-only. Trace2Skill produced one draft and applied one edit. There was no multi-patch merge.

The job stopped before evaluation when the runner referenced an unassigned configuration variable. There are no held-out Llama scores. This record predates the [training diagnostics pilot](../../../../alfworld/llama-pilot-s42/README.md).

[Per-game learning results](learning.csv) · [Worker and inspector diagnostics across both families](training-diagnostic.csv) · [Settings](settings.json) · [Model hashes](weights.json) · [Summary](summary.json) · [Times](timing.json) · [Tree](mcrdr/tree.json) · [Updated skill](trace2skill/SKILL.md)

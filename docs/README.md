# Documentation

**Start here:** the [repository README](../README.md) for what the project is and where things live. Benchmark results are in [results/](../results/README.md).

## How it works

| Doc | What it explains |
|---|---|
| [rdr-engine.md](rdr-engine.md) | The MCRDR engine: rules, cornerstone cases, and how feedback adds exceptions |
| [agent-evaluation.md](agent-evaluation.md) | The agent harness: no-skill / full-skill / selected-skill arms, cost accounting, limits |
| [pipeline-overview.md](pipeline-overview.md) | One page, with diagrams: what the worker, judge, inspector and checker each receive, and how the harness connects them |
| [verifier-learning.md](verifier-learning.md) | Learning from failed traces: verifier, merged proposals, new MCRDR rules, validation |
| [learning-design-decisions.md](learning-design-decisions.md) | Every design decision about the inspector, judge and checker, with the config switch for each ablation |
| [open-issues.md](open-issues.md) | Known bugs, proposed improvements and undecided questions |

## How to run it

| Doc | What it covers |
|---|---|
| [commands.md](commands.md) | Build a tree from a skill and query it (PowerShell) |
| [agent-commands.md](agent-commands.md) | Set up, run, score and report agent experiments, locally or on Colab |
| [verifier-learning.md#colab-trial](verifier-learning.md#colab-trial) | The Colab learning trial notebook |
| [local-qwen.md](local-qwen.md) | Optional local Qwen model on a Colab T4 GPU |
| [sopbench-bank-evaluation.md](sopbench-bank-evaluation.md) | The SOPBench Bank experiment |

## History

| Doc | What it was |
|---|---|
| [archive/base-skill-to-rdr-plan.md](archive/base-skill-to-rdr-plan.md) | The original plan for compiling a Markdown skill into an RDR tree (archived) |

# Open issues

Unresolved points carried over from the November 2026 working notes, checked against the code on 30 December 2026. Nothing here has been approved or implemented. Settled decisions are in [learning-design-decisions.md](learning-design-decisions.md).

## Bug: learning can crash when it resumes during a rule check

**Affects:** learning runs with the checker turned on. Fix it before the next one.

1. A judge call fails partway through the checker's reruns, for example because the connection to Jev drops. Learning stops and is restarted, as decision J7 intends.
2. On restart, the learner deletes the unfinished candidate tree and rebuilds it by asking the judge again.
3. Borderline answers can change, so the rebuilt tree differs from the one the saved reruns used. `run_experiment` then refuses to continue ("existing run differs").

This happened on 26 November at document 145 of the VAREX run `learn-jev-rootonly150`. Three borderline answers changed. The unfinished check was moved aside and redone.

**Proposed fix:** save the candidate tree and the insert result in the rule's checker folder, and load them on resume instead of asking the judge again. The code is `_insert` in `src/trace_learner/incremental.py`.

## Proposed improvements to learning

| Proposal | Why | Trade-off |
|---|---|---|
| Stop the checker at the first broken stored success, or after 2 or 3 | About 540 of 600 checker reruns were for rules that were rejected anyway | The retry feedback lists fewer broken documents |
| Catch rules that fire on nearly every stored success before rerunning | They are effectively unconditional, and each cost about 1¾ hours to check | Needs a cut-off for "nearly every" |
| Run checker reruns in parallel | They are independent of each other | Saves time only, not tokens |
| Declare the full diagnosis schema and force the inspector's submission call | 22 of 45 inspections had a refused submission, and 5 ran out of time | None noted |
| Rerun a broken success once more before rejecting the rule | Some breaks are chance | More reruns |
| List the fields that are still wrong in the retry feedback | Gives the inspector a clearer target | Longer prompt |

The counts come from the first 145 documents of `learn-jev-rootonly150`.

## Undecided questions

- Should a failed document be run again before it is inspected, since a single failure may be chance?
- The same seed does not reproduce a run exactly on our vLLM setup. How many repeats per task does the final comparison need?
- A suspected low-priority bug: stored success cases may go stale after the impact check. It has not been confirmed.

## Rules to review

These VAREX documents from that run failed and ended without a kept rule. They were listed for review, to tell bad rules from chance and pipeline problems.

- **Rejected by the checker:** GSA_3560, FDA-2541g_12-09-20-Secured, rh313aAUInteractive, opm1351a, DOC_20683, i-956, DOC_20654, 1067.1, lab175, 50059, SF329C-05, cdph192 (its retry was still pending)
- **Inspector ran out of time:** SF_282, i-956h, WH-381, cdph246
- **No rule proposed:** 50164 (wrong answer key), SF_39 (the worker ignored correct advice), getForm.ashx_id=VI-807 (not checked)

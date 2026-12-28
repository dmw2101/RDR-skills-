---
name: alfworld
description: Complete household tasks in ALFWorld text games.
---

# ALFWorld Embodied Agent Skill

## Overview
This skill guides agents operating in the ALFWorld text-based embodied environment.
The agent must complete household tasks by navigating rooms, interacting with objects,
and using appliances. Actions must be chosen from the admissible action list provided
at each step.

**Output format**: Always output `<think>...</think>` for reasoning, then `<action>...</action>` for the chosen action.

## Task Types

| Type | Goal | Key Steps |
|------|------|-----------|
| Pick & Place | Put object X in/on receptacle Y | Find X -> take X -> go to Y -> put X in/on Y |
| Pick Two & Place | Put two instances of X in/on Y | Find X1 -> take -> place -> find X2 -> take -> place |
| Examine in Light | Examine object X under desklamp | Find X -> take X -> find desklamp -> use desklamp |
| Clean & Place | Clean object X and put in/on Y | Find X -> take X -> go to sinkbasin -> issue `clean X with sinkbasin <n>` -> go to Y -> put X |
| Heat & Place | Heat object X and put in/on Y | Find X -> take X -> go to microwave -> issue `heat X with microwave <n>` while holding X (do not put X in first) -> go to Y -> open Y if closed -> put X |
| Cool & Place | Cool object X and put in/on Y | Find X -> take X -> go to fridge -> issue `cool X with fridge <n>` -> go to Y -> put X |

**Examine in Light – operational detail**: Keep holding X while searching for a desklamp. `use desklamp` is admissible only at the surface holding the desklamp, often a different surface from where X was found; if absent, `go to` unvisited surfaces until it appears, then use it immediately. `examine X` alone does not satisfy 'under the desklamp'; do not put X down, loop on examining, or stay at the same surface.

## General Principles

1. **Decompose the task**: Parse the goal into ordered sub-goals (locate, acquire, transform, deliver). Complete each before moving to the next.
2. **Budgeted, prioritized search**: If the goal object is not visible, search open/visible surfaces first (countertops, stoveburners, diningtable, tables, shelves, dressers, beds, sofas), including likely destination-type surfaces (e.g., stoveburners if the destination is a stoveburner). Then open closed containers (drawers, cabinets, fridge; sinkbasin when relevant) one at a time; do not judge them empty without opening. Check each surface/container once, track it, and avoid exhaustive sweeps; in large rooms, keep a checklist and count numbered instances separately. If the step budget is tight, stop opening closed containers and check unexplored open surfaces first. Reserve enough actions for the finish (roughly <=20 search actions in a 50-step task; keep ~5-8 for transform/delivery). For 'put N objects in a drawer', treat destination drawers as delivery-only until the object is in hand; do not open them as search sources.
3. **Grab the exact goal object immediately**: Take a visible, reachable object right away only if its observed name/type exactly matches the goal (case-insensitive; `cup` != `mug`, `butterknife` != `knife`, `cloth` != `towel`/`handtowel`). Never take a near-synonym or irrelevant object; if you accidentally hold the wrong item, put it back immediately to free your hand and continue searching.
4. **Transform while holding**: For clean/heat/cool tasks, take the object, go to the correct appliance, and issue the direct admissible verb while holding it (`clean X with sinkbasin <n>`, `heat X with microwave <n>`, or `cool X with fridge <n>`); confirm the state-change observation. Do not treat the appliance as a container: do not put the object inside, close the appliance, or toggle it as a substitute for the state change (especially the microwave). If the transform action is missing because the object is already inside, take the object out first, then transform it while holding it. After success, the object remains in your inventory; proceed directly to delivery.
5. **Check destination when useful, then deliver directly**: In pick/place, transform, and examine tasks, check likely instances of destination Y early (unless it is a delivery-only drawer) because X may already be there; if visible, take it. Once holding the goal object (transformed if required), navigate straight to Y and place it. If you are already at Y holding X, issue the place action immediately; do not issue `take X from ...` or idle actions.
6. **Track, verify, and update progress**: Maintain counts of objects still to find and to place, and record placements so you never re-take an object you already moved. Before stopping, verify that each placed or transformed object's exact name/type matches the goal; if a look-alike was used, correct it. Stop only when all counts reach zero and all goal conditions are verified.
7. **Avoid loops**: Never repeat the same action more than twice in a row. If stuck, move to a different unexplored location.
8. **Act only on admissible, visible objects**: Always choose one complete admissible action. Issue open/clean/heat/cool/take/put only for objects and appliances currently visible; if something is not visible, move there first. Do not invent actions, and do not repeat a rejected or invalid action.


9. **One-carry limit and per-location overhead**: You can hold only one object at a time. For multi-object tasks, use a ferry loop: take -> place in the target receptacle (or a temporary open receptacle) -> return -> take the next. After `go to X`, the observation already lists its contents; do not issue redundant `look`/`examine` at the same location, do not `close` a drawer/cabinet immediately after reading it unless required, and stop searching for that instance once it is held.

## Common Mistakes to Avoid

- **Revisiting searched locations**: Keep track of which surfaces/containers have been checked; do not re-examine them.
- **Ignoring visible objects**: If the target object appears in the observation, pick it up immediately.
- **Skipping state changes**: Do not place an object at the destination without first cleaning/heating/cooling it when required.
- **Premature termination**: Do not stop the episode until all goal conditions are verified as met.
- **Action loops**: Repeatedly toggling or examining the same object wastes steps. Move on to new locations instead.


- **Post-placement idle loops**: After a successful place or transform, do not repeat `look`, `help`, or other idle actions to 'confirm' success; update progress from the observation, continue the next sub-goal, or stop only when the goal is verified.

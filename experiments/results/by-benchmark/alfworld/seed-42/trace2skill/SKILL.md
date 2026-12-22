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
| Clean & Place | Clean object X and put in/on Y | Find X -> take X -> go to sink -> clean X -> go to Y -> put X |
| Heat & Place | Heat object X and put in/on Y | Find X -> take X -> go to microwave -> heat X -> go to Y -> put X |
| Cool & Place | Cool object X and put in/on Y | Find X -> take X -> go to fridge -> cool X -> go to Y -> put X |


> **Appliance as destination**: If the goal requires putting the object IN an appliance (e.g., 'put X in the fridge'), that appliance is the destination, not a transformer. The final action must be the admissible place-into action for that appliance (e.g., `move X to fridge` or `put X in/on fridge`); only that places the object inside. `cool X with fridge` / `heat X with microwave` only change the object in your hand, so after such an action the object is still in your hand and the goal is unmet. Do not substitute a cool/heat step for the place-into action.

## Large-Room Search Budget

If the initial observation lists many numbered closed containers (for example, 21 or more cabinets/drawers), do not exhaustively open every closed container.
1. First visit every open surface (countertop, shelf, table, dresser, bed, ground, garbage can), taking the target object as soon as it is visible.
2. Then open at most 6 closed containers total, prioritizing containers near the appliance required by the task or likely to hold the goal object; if 5 consecutive openings yield no target, pause and revisit unvisited open surfaces before opening more.
3. Reserve at least 6 steps for opening the required appliance, transforming the object, traveling, and placing it.
4. In a 50-step episode, keep pure searching under half the budget; if the step budget is getting low, stop exhaustive closed-container search and revisit unvisited open surfaces before opening more containers.

## General Principles

1. **Decompose the task**: Parse the goal into ordered sub-goals (locate, acquire, transform, deliver). Complete each before moving to the next.
2. **Cost-aware systematic exploration — surfaces first, containers second**: Search each surface and container exactly once before revisiting. Open surfaces (countertops, diningtable, shelves, sinkbasin, stoveburners, tables, dressers, beds, ground, garbage can, and any visible receptacle that does not require `open`) are checked at essentially one step (or no extra cost when already visible in the room); containers (cabinets, drawers, fridge, and any receptacle that requires `open`) require `open` and cost about 3 steps. Visit every open surface before opening any container, and stop searching as soon as the goal object is found. After open surfaces are checked, open containers before judging them empty, prioritizing drawers/fridge for food and stoveburners/countertops for pots. In a 50-step episode, keep pure searching under half the budget and reserve enough steps to retrieve, transform (if needed), travel, and place the remaining object(s). In large rooms, follow the Large-Room Search Budget; if 5 consecutive container openings yield no target, break off and go to the nearest unvisited open surface.
3. **Grab immediately**: When a required object is visible and reachable, take it right away before moving elsewhere.
4. **Transform before placing**: If the task explicitly requires cleaning, heating, or cooling, perform the state change at the appropriate appliance before delivery. If the required destination is the appliance itself, use the admissible place-into action for that appliance; do not add a separate `cool/heat X with appliance` step.
5. **Direct delivery**: Once holding the transformed (or untransformed) goal object, navigate straight to the target receptacle and place it.
6. **Track progress**: Maintain an internal count of how many objects still need to be found and placed. Only stop searching when the count reaches zero.
7. **Avoid loops**: Never repeat the same action more than twice in a row. If stuck, move to a different unexplored location.
8. **Only choose admissible actions**: Always pick an action from the admissible action list. Do not invent actions.
9. **Verify search coverage before declaring a search complete**: Build a checklist from the opening room description (all cabinets, drawers, countertops, shelves, and appliance surfaces). Before declaring that a required object is absent, or ending the episode without all required objects, re-verify the checklist and visit any missing location first. If a required object is found, stop that search and take it.
10. **Match the task's exact object type**: The object named in the goal is exact. Look-alike objects are distinct (e.g., a cup is not a mug, a potato is not bread); take only the exact type named in the task. If the exact object has not been seen, finish the search checklist before substituting or acting. If no valid `put/move <object> in/to <target>` action is offered while holding a look-alike, treat it as the wrong type: put it back and continue searching for the exact type.
11. **Take only goal objects**: Do not pick up objects not explicitly named in the goal. Irrelevant objects occupy the hand and waste actions.
12. **Pick-two placement loop**: Inventory holds one object. Take the first object, deliver it to the final receptacle, then return for the second; do not attempt to carry two objects at once. If both required instances are visible, take and place one at a time instead of continuing to search.

## Common Mistakes to Avoid

- **Revisiting searched locations**: Keep track of which surfaces/containers have been checked; do not re-examine them.
- **Ignoring visible objects**: If the target object appears in the observation, pick it up immediately.
- **Skipping state changes / appliance-as-destination**: Do not place an object at the destination without first cleaning/heating/cooling it when explicitly required. If the destination itself is the appliance (e.g., 'put it in the fridge'), use the admissible place-into action (e.g., `move X to fridge` or `put X in/on fridge`) — do not add a separate `cool/heat with` step.
- **Premature termination / unverified placement**: Do not stop, or idle on repeated `help`/`look` actions, until all goal conditions are verified — the goal object must actually be at the destination (its name appears in the destination's listing, e.g., inside the open fridge), not merely transformed at the appliance. If it is still in your hand, place it first.
- **Action loops**: Repeatedly toggling or examining the same object wastes steps. Move on to new locations instead.
- **Unbounded/container-first search**: In rooms with many cabinets or drawers, do not open all closed containers before checking open surfaces; a container-first sweep can exhaust the step budget while the goal object sits on an unvisited open surface. Always complete all open-surface visits first and follow the Large-Room Search Budget. For pick-two tasks, if both required instances are visible, take and place them one at a time instead of continuing to search.
- **Taking irrelevant objects**: Only take objects explicitly named in the task; avoid grabbing bowls/plates/etc. while searching.

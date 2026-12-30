# Rules MCRDR learned on ALFWorld

MCRDR started from the original skill and added these rules, one at a time, from failed learning games. A rule's advice is shown to the worker only when its condition holds for the task. The text is what the inspector model wrote, unedited, so it is not guaranteed to be correct.

## Rule 1

**Applies when:**

- `lf_goal_object_is_cup_or_mug` is true: True if the task sentence in the starting materials names 'cup' or 'mug' as the object to find, transform, or place. In this game 'cup' and 'mug' are two distinct object types, so this flag marks a lookalike-substitution risk.

**Advice:**

> 'cup' and 'mug' are distinct object types in this game; neither satisfies a goal that names the other. If the goal names a cup, only an object called 'cup' qualifies, and vice versa. If you see the lookalike type (e.g., a mug while looking for a cup), do NOT take it, even if general guidance says to grab immediately; keep searching unsearched receptacles (sinkbasin, drawers, shelves, cabinets, fridge) until you find the exact type. Before transforming or placing anything, verify the object name in your hand exactly matches the type named in the goal.

Learned from game train:0001.

## Rule 2

**Applies when:**

- `lf_room_has_many_cabinets` is true: True if the starting room description lists 12 or more numbered cabinets (e.g., it includes 'cabinet 12' or a higher number) among the visible locations, i.e., a large fleet of closed containers where an exhaustive open-and-close sweep would risk the 50-step budget.

**Advice:**

> 1. Check open surfaces first: before opening any cabinet or drawer, go to each countertop, diningtable and stove (one action each) and take the target object immediately if you see it there. 2. Open closed containers only after every open surface has been visited; when inspecting a cabinet you do not need to close it afterwards - skipping 'close' saves one action each. 3. With a 50-action budget and 12+ cabinets, never begin an exhaustive cabinet sweep until you have confirmed you have visited all open surfaces.

Learned from game train:0002.

## Rule 3

**Applies when:**

- `lf_task_find_two_and_put_them_in` is true: The task sentence is phrased 'find two (or other plural) X and put them in Y', i.e. it contains an explicit 'find' clause joined by 'and put them in' (for example 'find two cd and put them in drawer'), rather than the direct 'put (two) X in Y' phrasing.
- `lf_room_has_many_drawers` is true: True if the starting room description lists 8 or more numbered drawers (e.g. it contains 'drawer 8' or a higher number) among the visible locations, so a full go-open-close sweep of drawers would consume 24 or more of the 50-step budget.

**Advice:**

> 1. Never sweep destination containers first. For 'find two X and put them in ...' goals, first visit every open surface (dresser, shelf, table, bed, countertop) with one 'go to' each and take the copies you find. 2. Open closed drawers only if copies are still missing; after opening, skip 'close' to save one step per drawer. 3. You can hold only one object: if you still need a second copy, first place the one in your hand in the target drawer, then go back and take the second. Finish only after both copies are placed.

Learned from game train:0013.

## Rule 4

**Applies when:**

- `lf_goal_object_is_pot` is true: True if the task sentence in the starting materials names 'pot' as the object to find, transform, or place (e.g. 'cool some pot', 'put a pot in cabinet'). In this game 'pot' is a distinct object type, separate from lookalike types such as kettle, pan, plate, bowl or potato, so this flag marks a lookalike-substitution risk.

**Advice:**

> 1. For goals naming 'pot', only an object literally named 'pot N' qualifies. Kettle, pan, plate, bowl and potato are distinct types — never take or cool them as substitutes. 2. If a surface shows only lookalikes (e.g. a kettle on a stoveburner), leave it and move to the next unvisited surface; check every stoveburner and countertop. 3. Before transforming or placing, verify the object in hand is exactly 'pot'; 'cool X with fridge 1' appears only for the right coolable object, so if it is missing you hold the wrong object — set it down and keep searching.

Learned from game train:0014.

## Rule 5

**Applies when:**

- `lf_task_is_cool_and_place` is true: True if the task sentence in the starting materials is a cool-and-place task: it contains the word 'cool' (e.g., 'cool some lettuce and put it in diningtable'), meaning the goal object must be cooled with the fridge before being placed. False for tasks using other verbs such as heat, clean, examine, find, put, or move.

**Advice:**

> For a cool task the goal is a food item, and foods sit on OPEN surfaces, not in cabinets or drawers. 1) Before opening ANY cabinet or drawer, go to every open surface named in the room description (diningtable, countertop, table, sofa, bed, shelf) — one step each. 2) If the food is still not found, open the fridge and check inside. 3) Never repeat 'look' or 'inventory' more than twice in a row; move to a new location instead. 4) Pick up and carry only the goal object; do not take, move, or examine other objects.

Learned from game train:0022.

## Rule 6

**Applies when:**

- `lf_room_has_many_cabinets` is true: True if the starting room description lists 12 or more numbered cabinets (e.g., it includes 'cabinet 12' or a higher number) among the visible locations, i.e., a large fleet of closed containers where an exhaustive open-and-close sweep would risk the 50-step budget.
- `lf_room_has_15_or_more_cabinets` is true: True if the initial room description lists 15 or more numbered cabinets, i.e., it contains 'cabinet 15' or any higher-numbered cabinet (e.g., 'cabinet 18', 'cabinet 20') among the visible locations. In such rooms a full cabinet-and-drawer sweep costs 30+ of the 50 actions, so every one-action location (including the sinkbasin) must be checked before opening any cabinet.

**Advice:**

> 1. Before opening any cabinet or drawer, go to every other location listed in the room exactly once: each countertop, the sinkbasin, each stoveburner, the fridge (open it), and any toaster, garbagecan, coffeemachine, or shelf. The sink is a place objects can be, not just an appliance. 2. Only then open cabinets in number order (go+open, never close) and take the exact target type the moment it appears. 3. Never start a cabinet sweep unless the remaining budget can still cover finding the object plus take, transform, and place.

Learned from game train:0023.

## Rule 7

**Applies when:**

- `lf_task_heat_food_item` is true: True if the task sentence is a HEAT task whose object is a small food item: it starts with 'heat some ...' (or 'heat the ...') and the object named is a food such as potato, bread, tomato, pepper, lettuce, egg, or lemon (e.g. 'heat some potato and put it in sidetable'). False for non-heat tasks (put/find/cool/examine) and false for heat tasks whose object is a container.
- `lf_task_is_cool_and_place` is false: True if the task sentence in the starting materials is a cool-and-place task: it contains the word 'cool' (e.g., 'cool some lettuce and put it in diningtable'), meaning the goal object must be cooled with the fridge before being placed. False for tasks using other verbs such as heat, clean, examine, find, put, or move.

**Advice:**

> For 'heat some <food>' tasks: food sits on open surfaces (diningtable, countertop, sidetable); stoveburners hold only pans and pots (tools, not food). 1) Before opening any cabinet or drawer, or going to the microwave, go to every open surface named in the room and take the food the moment you see it. 2) Carry only the goal food; never take, move, or examine pans, pots, or other objects - if you picked up the wrong item, put it back and resume the surface sweep. 3) Go to the microwave only once 'heat <food> with microwave 1' is in the admissible list.

Learned from game train:0024.

## Rule 8

**Applies when:**

- `lf_task_examine_under_desklamp` is true: True if the task sentence in the starting materials says to look at or examine some object under the desklamp, i.e. the goal text contains the phrase 'under the desklamp' (an Examine-in-Light task). Judged from the task sentence only, not from room contents.
- `lf_task_is_cool_and_place` is false: True if the task sentence in the starting materials is a cool-and-place task: it contains the word 'cool' (e.g., 'cool some lettuce and put it in diningtable'), meaning the goal object must be cooled with the fridge before being placed. False for tasks using other verbs such as heat, clean, examine, find, put, or move.

**Advice:**

> Examine-under-desklamp tasks: keep the goal object in your hand the whole time. At the desklamp's location, run use desklamp while still holding the object; never place the object on the shelf or desk first - the task completes only if you hold the object when the lamp is used. If a lamp use does not complete the task, check inventory: if the goal object is not in hand, pick it up from where it is and use the desklamp again. Do not end the episode or repeat help before retrying the hold-and-use sequence.

Learned from game train:0036.

## Rule 9

**Applies when:**

- `lf_task_clean_and_place_multi_instance_destination` is true: True if the task text requires placing an object in a clean state (i.e. the goal says 'a clean X in/on Y' or 'clean X and put it in Y'), AND the starting room description lists two or more numbered instances of the destination receptacle type Y named in the task (e.g. stoveburner 1, stoveburner 2, ...).

**Advice:**

> 1) Do not exclude the destination receptacle type from your search. If the object is not visible at start, first 'go to' every instance of the destination type (they are open surfaces, no open action needed); the object is often already on a different instance of the destination type. 2) Only after checking all destination instances, search cabinets, drawers, shelves, and other containers once each. 3) When found: take the object, clean it at the sink, then place it in the destination. Before finishing, verify you visited every instance of the destination type.

Learned from game train:0043.

## Rule 10

This refines [rule 5](#rule-5) and is checked only when rule 5 also applies.

**Applies when:**

- `lf_task_is_cool_and_place` is true: True if the task sentence in the starting materials is a cool-and-place task: it contains the word 'cool' (e.g., 'cool some lettuce and put it in diningtable'), meaning the goal object must be cooled with the fridge before being placed. False for tasks using other verbs such as heat, clean, examine, find, put, or move.
- `lf_goal_object_is_pan` is true: The task statement names a 'pan' as the object to be found/cooled/placed (e.g. 'cool some pan and put it in diningtable'). True iff the goal object word in the task is 'pan'; false for every other object type (pot, cup, mug, plate, tomato, bread, etc.) and for tasks that do not involve a pan.

**Advice:**

> Cool tasks can target cookware (a pan), not only food — the goal names the exact object to find. 1) Match the name exactly: a 'pan' goal is satisfied only by an object called 'pan'; a pot, plate, or potato is not a pan. If you see a lookalike, do NOT take it; keep checking unsearched surfaces, including every stoveburner. 2) Once holding the exact object, go to the fridge and run 'cool <object> with fridge 1', then carry it to the target surface and place it. 3) Do not place the object before cooling it, and do not end the episode until the cooled pan is on the diningtable.

Learned from game train:0049.

## Rule 11

**Applies when:**

- `lf_task_find_two_and_put_them_in` is true: The task sentence is phrased 'find two (or other plural) X and put them in Y', i.e. it contains an explicit 'find' clause joined by 'and put them in' (for example 'find two cd and put them in drawer'), rather than the direct 'put (two) X in Y' phrasing.
- `lf_room_has_many_drawers` is false: True if the starting room description lists 8 or more numbered drawers (e.g. it contains 'drawer 8' or a higher number) among the visible locations, so a full go-open-close sweep of drawers would consume 24 or more of the 50-step budget.
- `lf_room_has_many_cabinets` is false: True if the starting room description lists 12 or more numbered cabinets (e.g., it includes 'cabinet 12' or a higher number) among the visible locations, i.e., a large fleet of closed containers where an exhaustive open-and-close sweep would risk the 50-step budget.

**Advice:**

> 1. You can hold only one object: as soon as you take the first of the two required copies, carry it straight to the destination and place it there before going back for the second. 2. Never move a found goal copy to any receptacle other than the task destination - never put it back into the container where you found it. 3. After every take/move, re-read the observation to confirm what you are carrying and what is where; keep a count of copies still needed and finish only when both copies are placed at the destination.

Learned from game train:0067.

## Rule 12

**Applies when:**

- `lf_task_find_two_and_put_them_in` is true: The task sentence is phrased 'find two (or other plural) X and put them in Y', i.e. it contains an explicit 'find' clause joined by 'and put them in' (for example 'find two cd and put them in drawer'), rather than the direct 'put (two) X in Y' phrasing.
- `lf_room_has_many_drawers` is false: True if the starting room description lists 8 or more numbered drawers (e.g. it contains 'drawer 8' or a higher number) among the visible locations, so a full go-open-close sweep of drawers would consume 24 or more of the 50-step budget.

**Advice:**

> For 'find two X and put them in Y' goals you can hold only one object at a time. 1. The moment you take the first X, go straight to the target Y (any matching drawer/receptacle), open it if closed, and put X in it. 2. Only after the first X is placed, search for the second X: open surfaces first, then cabinets in number order. 3. If 'take' of a visible second copy is rejected as invalid while you still hold the first, your hand is full: put the held object into the target Y first, then take the second. Never end the task with an object still in your hand.

Learned from game train:0122.

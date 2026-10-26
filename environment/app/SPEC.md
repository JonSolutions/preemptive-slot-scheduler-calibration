# Finite-horizon dispatch contract

`/app/dispatch/engine.py` plans the next shift for a small, heterogeneous manufacturing cell. The previous rule-based dispatcher is an admissible heuristic on some inputs, but its output is not necessarily the best feasible shift plan. The deliverable is an **optimal, deterministic schedule for the entire supplied horizon**, not a simulation of a prescribed greedy priority rule.

Run the collected file with two paths:

```
python3 /app/dispatch/engine.py INPUT.json OUTPUT.json
```

All indices below refer to input-list order. Inputs are valid JSON objects and have at most nine slots, three machines and five jobs. Graded instances have at least one schedule that completes every job by the horizon. All numeric values are integers; arrays have the specified lengths. No network access or third-party library is needed for evaluation.

## Input

- `scenario_id`: string, echoed unchanged in the output.
- `horizon`: positive integer `H`. Slots are `0, …, H-1`.
- `machines`: ordered array. Every machine has `id` (string), `class` (nonnegative integer), `energy` (positive integer), `initial_family` (nonnegative integer or `null`), and `availability` (array of `H` entries, each `0` or `1`).
- `jobs`: ordered array. Every job has `id` (string), `arrival` (first eligible slot), `work` (positive processing units), `due` (positive slot boundary), `weight` (positive tardiness coefficient), `family` (nonnegative integer), `eligible_classes` (nonempty array of machine classes), and `requires` (array of prerequisite job indices). Prerequisite indices are distinct, refer to earlier jobs in the array, and are acyclic.
- `slot_cap`: array of `H` nonnegative integers, specifying the maximum combined power draw in each slot.
- `window`: a positive integer `W` no greater than `H`.
- `window_cap`: nonnegative integer, the largest cumulative power draw permitted over any `W` consecutive slots, including the shorter prefix windows at the start of the horizon.

## Feasible slot decisions

A slot contains one decision for every machine: either idle (`-1`) or the index of a job. A machine with `availability[t] = 0` must be idle. A selected job must have arrived, remain unfinished, satisfy the machine's class restriction, and have **all its predecessors completed in an earlier slot**. It can be selected on at most one machine in the slot. Different machines may be assigned different jobs simultaneously. These conditions are evaluated from the state at the **beginning** of the slot.

Each machine remembers one family, initially `initial_family`; `null` represents a cold machine. Idling or being unavailable preserves this memory. Selecting a job of a different family (including any selection when cold) consumes the whole slot as setup, changes the machine's remembered family, and does not reduce the job's remaining work. Selecting a job whose family matches the remembered family processes **exactly one unit** during that slot. A finished job records that slot number as its completion. Preemption is permitted; a later processing slot can use another eligible machine, provided any required setup is paid there. A setup and processing cannot happen on the same machine in the same slot.

An active machine draws its `energy` value for the slot, whether it sets up or processes. An idle machine draws zero. Write `draw[t]` for the sum over active machines in slot `t`. Both constraints must hold:

```
draw[t] <= slot_cap[t]
sum(draw[k] for k in range(max(0, t-W+1), t+1)) <= window_cap
```

A slot's entire simultaneous action must satisfy both caps. The window includes setup energy and does **not** reset when a machine becomes idle, changes family or is unavailable. Every job must finish no later than slot `H-1`.

## Which feasible schedule to return

Among complete feasible schedules, minimize the following ordered objective **lexicographically**:

1. Total weighted tardiness: `sum(job.weight * max(0, completion_slot + 1 - job.due))`.
2. Total number of setup slots, across all machines.
3. Total energy units drawn over the horizon, counting setup and processing.
4. The entire schedule in time-major, then machine-index order. For this last comparison, every job index is smaller than idle; treat idle as `len(jobs)`. Thus a tie is resolved by comparing the flattened schedule after replacing `-1` with `len(jobs)`.

These are successive tie-breaks, not a weighted sum. The fixed schedule tie-break makes the correct answer unique without prescribing any algorithm or internal representation.

## Output

Write `OUTPUT.json` as an object containing **exactly** these five keys:

- `scenario_id`: the unchanged input string.
- `schedule`: exactly `H` arrays, each containing exactly one integer per input machine in machine order. Entries are the selected job index or `-1` for idle.
- `completions`: one integer completion-slot index per job, in input order.
- `setups`: one nonnegative integer per machine, in machine order.
- `objective`: an object containing **exactly** `weighted_tardiness`, `setup_slots` and `energy_units`, each a nonnegative integer. Their meanings are the first three objective components above.

No extra keys are permitted at any level. The grader replays the schedule, verifies every transition and capacity window, and compares it with independently computed optimal outputs on sealed instances. `/app/data/example.json` and `/app/data/example_expected.json` demonstrate the file format but are not the complete test set.

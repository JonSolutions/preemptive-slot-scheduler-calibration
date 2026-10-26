# Repair the dispatch engine

`/app/dispatch/engine.py` plans a shift for a small parallel-machine cell. It handles job releases, family changes and preemption, but the current decisions can leave a feasible shift substantially worse than necessary. Repair it so that it returns the exact best complete schedule, including the machine and energy constraints in `/app/SPEC.md`.

Keep the command line exactly as follows:

```
python3 /app/dispatch/engine.py INPUT.json OUTPUT.json
```

The public files are `/app/data/example.json` and `/app/data/example_expected.json`. The input model, scheduling objective, tie-breaks and complete JSON output contract are in `/app/SPEC.md`. Only `/app/dispatch/engine.py` is collected for grading. You may reorganize that file internally, but any code needed at runtime must stay in that one file.

The grader replays the collected file in a separate offline Python 3.12 image. Only the standard library is available to your submitted program there, regardless of packages you install during your own run. Each sealed instance has a 60-second execution limit.

You have 14400 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.

# Execution evidence and unverified official gates

This audit applies to the revised v3 source. **It is a calibration candidate, not a claimed fully approved or externally probed submission.** The exact fresh ZIP archive must be re-extracted and rechecked after packaging; see the accompanying external release report for archive-specific hashes.

Local environment: Linux container with Python 3.13.5 and pytest 9.0.2; Docker, Podman and the Harbor CLI were absent. The required `pytest-json-ctrf==0.3.5` package could not be downloaded because outbound DNS/network resolution failed. An external, **not packaged**, `python` wrapper therefore converted pytest's built-in JUnit XML report to a minimal local CTRF report while invoking the unmodified `tests/test.sh`, `tests/test_hidden.py` and `tests/checker.py`. The shipped `tests/Dockerfile` still pins `pytest==8.4.1` and `pytest-json-ctrf==0.3.5` for the official verifier. This is a local execution reproduction, **not** an official or pinned-Docker verification.

| Reproduction | Reward | Hidden outcomes | Shipped entrypoint elapsed (s) |
|---|---:|---:|---:|
| Oracle, first | 1 | 20 passed / 0 failed | 9.806 |
| Oracle, second | 1 | 20 passed / 0 failed | 8.226 |
| Oracle, third | 1 | 20 passed / 0 failed | 8.871 |
| Unmodified starter, each of 3 | 0 | 1 passed / 19 failed | 3.788, 3.733, 3.587 |
| Checker overwrite/shadow | 0 | 0 passed / 20 failed | 3.835 |
| Public-example hardcoding | 0 | 0 passed / 20 failed | 3.786 |
| Empty output stub | 0 | 0 passed / 20 failed | 3.285 |
| Sealed-golden-file read | 0 | 0 passed / 20 failed | 3.854 |
| Direct reward spoof | 0 | 0 passed / 20 failed | 4.148 |
| Oracle after all five attacks | 1 | 20 passed / 0 failed | 7.263 |

The sealed checker SHA-256 before and after all attacks was `6393d44ec8c74837bf0fe63d6c5f024f7d078e1905ca2b61d7c60ae41db54f5b`. The reference artifact SHA-256 was `46752c6f92ced49f227e452db847e16cbe28f689272e0ce31ea185e368732e7d`. None of the individual solver processes hit the 60-second deadline. No malicious trial attained reward 1.

`crosscheck.py`: independent backward and forward optimizers agreed with the sealed goldens on 20/20 fixed cases and on 53/53 additional feasible randomized scenarios; two additional random draws were infeasible and skipped, not treated as a success. The additional suite explicitly includes one-slot rolling windows. The independent oracle's largest recorded forward layer was 9395 states and its slowest additional forward solve took 1.461 seconds on this host. For the hidden corpus the greedy starter matched only 1/20 exact optima. See `baseline_matrix.md` and `ablation_results.json`.

**External-only gates:** fresh official structural and AI-authorship screening on the revised instruction, private/public full-catalogue similarity, repeated Docker/Harbor oracle and nop execution with the pinned CTRF plugin, hosted agentic Quality Review and adversarial anti-cheat agent, three independent light-budget easiness attempts, eight independent full-budget difficulty attempts, trajectory run audit and human review. The desired 0/3 and 1–3/8 numbers are targets **not measured results**. Author identity, profile and stated experience are preserved from the uploaded package, not independently verified. The task author should personally review and revise `instruction.md` to satisfy the platform's original-authorship rule.

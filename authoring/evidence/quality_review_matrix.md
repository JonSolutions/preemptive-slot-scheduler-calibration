# Quality review, criterion by criterion

Audit basis: the saved science-task authoring instructions and the accessible prior 34-row §5 review matrix. `E` means actually exercised locally against the shipped files (sometimes with the separately disclosed CTRF shim), `S` means inspected statically, and `X` means the current official platform verdict remains unavailable. An `E` finding does not substitute for a passed hosted stage; a subjective `S` finding is not an LLM-review pass.

| Archived criterion | Status | Evidence or limit |
|---|---|---|
| No extraneous files | S | Final archive scan excludes pyc, cache, `.git`, node modules, logs, local shim and scratch files. Only permitted root paths are included. |
| Agentic task quality | S/X | The new task optimizes complete schedules across retained setup, prerequisite and rolling energy states; hosted agentic judgement has not been rerun. |
| Anti-cheat robustness | E/X | Five actual malicious artifact replacements through `tests/test.sh` all returned 0; official open-ended adversarial agent not run. |
| Binary reward | E | `tests/test.sh` writes a default 0 and writes 1 only when every pytest case succeeds; observed scores were exclusively 0 or 1. |
| Category and tags | S | Mathematical Sciences / Operations Research & Optimization; tags now identify energy-constrained exact scheduling rather than generic discrete-event coding. |
| CTRF reporting | S/E/X | Verifier Dockerfile pins pytest 8.4.1 + pytest-json-ctrf 0.3.5; `test.sh` requests CTRF. Local source-path execution used an **external JUnit-to-CTRF shim**, not the actual plugin. |
| Deterministic reproducibility | E/X | Three identical oracle outcomes of 20/20 and three identical nop outcomes of 1/20; pinned-Docker behavior unmeasured. |
| Difficulty | E/S/X | Four measured incomplete solvers fail 4–19 hidden instances; no independent three-run easiness or eight-run difficulty outcomes. |
| Difficulty explanation quality | S/X | Metadata identifies synthetic data, realistic shift use, a concrete nonlocal reasoning gap and who performs the work; hosted reviewer may disagree. |
| Do-not-modify enforcement | E/S/X | Candidate artifact chowned root, chmod 0555, run as UID 10001; `/tests` and reward root-only locally. Exact Docker isolation not exercised. |
| Environment hygiene | S | Agent Dockerfile copies only `environment/app`; no sealed goldens, solver or grader; no runtime package downloads. |
| Essential difficulty | E/X | Greedy 1/20, rolling-blind 11/20, setup-blind 2/20, precedence-blind 16/20. Strong agent success rates unknown. |
| Functional verification | E | Checker independently replays state/energy/precedence and compares sealed optima; 20/20 agreement with independent golden generation. |
| Instruction concision | S/X | Task instruction is compact, exposes all artifact paths and points to public behavioral contract without procedure-level coaching; current AI authorship stage not run. |
| Interesting technical content | S/X | Multi-period energy restriction couples across tools with setup and precedence; science reviewer judgement pending. |
| Novelty | S/X | Substantively different from original one-line sort correction and known adjacent tasks; limited public search found related named models, not a certified private-catalogue result. |
| Outcome verification | E | Local evaluator rejects invalid transitions, incomplete jobs and incorrect scores; sealed exact goldens reject feasible but suboptimal or tie-incorrect outputs. |
| Separate verifier configuration | S | `environment_mode="separate"`; distinct `tests/Dockerfile`, offline verifier, only one declared artifact. |
| Solution explanation quality | S | Metadata and README explain full-horizon optimization, preserved state and structurally separate forward oracle. |
| Solution quality | E/X | Backward reference and independent forward solver agree on 20/20 sealed plus 53 additional feasible randomized cases; hosted 60-second Docker performance unmeasured. |
| Solvability | E/X | Real general reference scores 1 on all three local runs; official full-budget agents and Docker oracle pending. |
| Structured data schema | E | Strict exact top-level/nested keys, array lengths, integer types, machine ordering and scenario ID checked before mathematical replay. |
| Task name | S | The task keeps its original three-word slug and required organization prefix exactly once in `[task].name`. |
| Task security | E/S/X | Root-only sealed verifier; reduced UID sandbox; tested checker shadow, public hardcoding, empty stub, sealed-file read and reward spoof; Docker boundary pending. |
| task.toml schema | S/X | TOML parses; full science metadata, resource limits, public agent network and offline separate verifier; official parser not run. |
| Test-instruction alignment | S/E | Strict five-field schema now matches verifier exactly, including no extra keys; all generated scenarios use disclosed legality and objective semantics. |
| Typos and precision | E/S | Source and instructions specify integer slot boundaries and rolling prefixes; starter emits real newline, parses as JSON. No dangling inconsistent v2 lexicographic key. |
| Verifiability | E | Each submission must beat stored canonical optima and satisfy an independent transition audit; nop and every tested cheat score 0. |
| Verification explanation quality | S | Metadata names independent golden source, seeds, scenario count and offline unprivileged execution; run numbers reconcile with validation evidence. |
| Verifier execution isolation | E/S/X | Local UID 10001 and root-owned checker protected against five attacks; container separation is configured but not locally exercised. |
| Artifact efficiency | S | One portable Python artifact; twenty small sealed JSON cases; no checkpoint collection, sidecars, package installs or massive input corpus. |
| Expert time estimate | S/X | 12-hour focused-OR estimate is an authoring judgement, not empirical evidence; user should verify author experience and actual effort. |
| Resource configuration | S/E/X | Agent 4 h, 2 CPUs, 4 GiB, 10 GiB, 0 GPU; local runs within 10 s across 20 scenarios; official Docker resource timing unknown. |
| Reviewability | S | Fixed seeds, case manifest, two independent solvers, crosscheck, ablations, attack scripts and per-stage validation notes. |

**Open blockers before calling this submission validated:** live structural/AI/similarity/reference/quality/anti-cheat stages for the exact new archive; real Docker image with its pinned CTRF plugin; hosted 0/3 and a nonzero accepted 8-run result; complete trajectory audit; final human review. The complete latest private §5 wording was not available—this matrix follows the accessible archived 34-criterion copy and the saved public authoring page, and does not certify unknown changed rubric items.

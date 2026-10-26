# Provenance and disciplinary context

All 20 sealed instances are deterministic **synthetic** inputs; no plant data, personal data or existing benchmark questions were copied. `generate_cases.py` uses recorded per-case random seeds and independent forward state-layer optimization to create the goldens. `solution/reference_scheduler.py` independently computes the same outputs using backward memoized optimization, and every case must match before release. The grader uses only sealed outcomes plus a full replay of the submitted trajectory.

Related, established scientific models—not a source for this exact combination or answer set—include:

- Kim, Choi and Lee (2007), *Scheduling algorithms for parallel machines with sequence-dependent set-up and distinct ready times: Minimizing total tardiness*, DOI 10.1243/09544054JEM779.
- Sanati, Moslehi and Reisi-Nafchi (2023), *Unrelated parallel machine energy-efficient scheduling considering sequence-dependent setup times and time-of-use electricity tariffs*, DOI 10.1016/j.ejco.2022.100052.
- *Parallel-machine scheduling to minimize tardiness penalty and power cost*, Computers & Industrial Engineering 64(1), 2013, DOI 10.1016/j.cie.2012.10.002.

The exact contract here is an authored finite-slot composite using setup-memory retention, release dependencies, per-machine eligibility, time-dependent outages and overlapping electricity windows, followed by a lexicographic multistage objective. The cited literature supports the practical modeling ingredients; it does not establish novelty of every element or supply the goldens.

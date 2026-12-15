# MR03-PHYS · independent physical checks

Interactive review, 2026-12-15 02:05–02:06 Europe/Paris. Start at targeted PR43
mirror 860c8cf017e8a599c3127c675214342e6c5ab450. End with two new files and this
journal awaiting the MR03 integrator's commit. No remote writes.

Read AGENTS, charter, scoped state/decisions/indexes, MR02 journal, manifest and
summary, the pinned sc_mcm and sc_iom engines, tracer clock, MR00 source,
checkpoint, ledger and comparison. Added research/mr03/physical.py and
research/mr03/test_physical.py. Run python -m pytest -q research/mr03/test_physical.py.
Only constructed DEV (73125001) fixtures. No pilot trajectories.

**HYPOTHESIS.** Production of attractant uses incoming density and updated
memory. Global erasure forces equal first channel outputs. With c initially
matched, Δc at +1 is 0.02 times the entering density difference, even with
writing disabled. Old uptake and passive cohort composition cannot distinguish
future physical trajectories once the five physical fields and memory match.

**WHAT WOULD FALSIFY THIS?** A first-step or general balance mismatch above
the frozen tolerance, or any physical byte mismatch in an auxiliary-only pair.
The helper checks each arm before differencing to catch common corruption.

**OBSERVED.** Initial relative import failed during isolated test collection
before package initialization. Switched to the absolute package name.
Six checks passed covering both writing modes, an impulse across periodic seams,
stale feedback, a common corruption, and distinct cohort partitions plus
different lagged uptake over 16 steps crossing the feed-cohort boundary.

**INFERRED.** The controls support the pinned update and specific zero-memory
identity. A difference of mean uptake can still affect the first rewrite. At
later steps both memory channels enter attractant production. This calculation
assumes the pinned C1c feedback gain and living mask. Handoff to integrator
to apply c_budget to all paired transitions and retain all failures.

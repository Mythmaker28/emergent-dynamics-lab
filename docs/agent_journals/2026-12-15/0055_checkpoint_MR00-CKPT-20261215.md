# MR00-CKPT-20261215 · Checkpoint subagent

15 December 2026, 00:55–00:58 Europe/Paris. Interactive development for MEMORY-RESTORATION-00.
Started in a targeted extraction of PR35 `298b670d961e4915753e2cfcba0b96738af63284`
without a local Git index. Ended with the two code files and this journal for the
integrator on `research/memory-restoration-00-20261215`. The scratch Git index
created during the session is separate from the remote base. No remote writes by this role.

Read AGENTS, charter, scoped state/decisions/indexes, paper journal, release manifest
and summary, S2, PR42 protocol and D-093. Traced `causal_confirm.seed_world`,
`exp_sc_00.seed_state`, scaffold, tracer, IOM and MCM source/configuration.
Added `research/mr00/{checkpoint,test_checkpoint}.py`. The NPZ binds eight arrays,
clock, engine parameters, boundary, RNG provenance and version with SHA-256.
The initializer discards its local generator. There is no live RNG in the step.
Only unforced native C1c continuation with normal or disabled writing is supported.

**OBSERVED** — `python -m pytest -q research/mr00/test_checkpoint.py` passed 7/7.
Both continuations matched every bit through the step-200 feed switch. Missing fields,
one-ULP damage and altered metadata were rejected. A separate development check used
`e = cc.build(cc.MEM_INTACT)`, `s = cc.seed_world(73125001)` and 800 successive
`s = e.step(s)` calls, checking `validate(e,s)` each step. Maximum absolute
cellwise cohort partition error was 3.22e-15 density units. At step 800, 21 of
4,096 cells were outside the alive mask and the checkpoint reserialized identically.
No failures or pilot seeds. Historical checkpoints remain unavailable in D-093's scope.

**INFERRED** — these particular snapshots support exact in-environment forks.
**HYPOTHESIS** — the same representation suffices at the pilot boundary.
**WHAT WOULD FALSIFY THIS?** Any field divergence from uninterrupted continuation,
or a pending external drive or random stream. No cross-platform guarantee.
Handoff to integrator for the independent passive ledger and sham checks before pilot use.

# MR03-READ · independent reconstruction of published contrasts

Interactive reviewer, 15 December 2026 02:33–02:35 Europe/Paris. Start and end
on the targeted mirror of PR43 at 6452c51209feeeb7ad67e8ebac119e4fada70cc1.
No simulation, staging or remote write. Integrator owns the commit and indexes.

**HYPOTHESIS.** The nine measured concentrations in each history reproduce
the reported sign changes, density comparison and endpoint table without importing
the simulator, its reader or previous analysis scripts.
**WHAT WOULD FALSIFY THIS?** A mismatch in signed contrasts, ratios, table
rounding, support or the integrated ledger for world 103.

**Actions.** Read AGENTS, charter, scoped state and decisions, indexes, latest
journal, MR03 manifest and report, archived sequences, CSV and manuscript
paired.tex and values.tex. Added research/verify_mr03_patterns.py and
research/test_verify_mr03_patterns.py. Used 48-digit decimal arithmetic
on serialized values. LR minus RL is formed sitewise before spatial projection.
The centre column enters the RMS check. No projection uses stored scores.

Reproduce from repository root with

```bash
python -I -S research/verify_mr03_patterns.py
python -m unittest -v research.test_verify_mr03_patterns
```

**OBSERVED.** 408 complete CSV rows checked for contrasts, interactions and
ratios. All 72 numerical cells in the manuscript endpoint table agree. Six
tests passed including corruptions in memory. All 12 paired channel series
show the tie at +1, negative Nc at +2 and positive Nc at +16. First positive
lags after the negative phase in seed order (fast, slow) were (10,11),
(11,12), (11,12), (12,13), (13,14), (13,14). The four new starts yield
0.01309835–0.05013347% for Nc divided by erasure alone. The maximum absolute
relative difference between the density control and Nc is 0.8951913% (106,
slow). The 103 fast signed budget closes at +2 and +16. Its +16 sum is
0.38784342 millionths of concentration.

**Discrepancy.** The minimum at +2 across all channels was −0.0155709531
millionths (102, slow), which rounds to −0.01557. The working manuscript
reported −0.01558. Reported to the integrator for correction. No recalibration.

**INFERRED.** The archived spatial observations support the numerical claims,
including the failed prediction. This arithmetic check cannot independently
establish simulator correctness, reconstruct full-grid states, isolate an
exclusive physical pathway or resolve cross-platform compression differences.

**Handoff.** Correct the small +2 rounding issue and preserve the exploratory
scope, fixed-world denominators and separate attribution of the post hoc example.

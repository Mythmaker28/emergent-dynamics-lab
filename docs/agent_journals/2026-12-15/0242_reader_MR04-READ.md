# MR04-READ · independent endpoint reader

Interactive reviewer, 15 December 2026 02:42–02:43 Europe/Paris. Start and end
on PR43 mirror at 556d8ade0be3d1b8f1927f9fdc03454f82b5c29d as provided by
the integrator. Local code only. No Git operation or simulator call.
Read the project context, indexes, prior MR03 readout and integrator's MR04
schema. Added research/verify_mr04.py and research/test_verify_mr04.py.

**HYPOTHESIS.** A nine-cell interaction may be invisible to the signed
left/right contrast despite a large spatial discrepancy.
**WHAT WOULD FALSIFY THIS?** A central-cell perturbation changing the signed
contrast, or one failing to increase the spatial discrepancy in the fixture.

**OBSERVED.** Six synthetic tests passed with
`python -m unittest -v research.test_verify_mr04`. No test failures.
The centre perturbation retained the 1% scalar boundary and pushed the
spatial fraction above one. Exact zero denominators produce blank ratios.

**INFERRED.** The two checks detect different discrepancies. No empirical
MR04 result was inspected. The schema and actual inventory remain to be tested.

**Handoff.** Integrator to run `python -I -S research/verify_mr04.py` from
repository root once the four archives exist. CSV values are fractions in q,
q_rms and global_on_over_pre, with I expressed in native concentration units.
The reader rejects early support loss, unmatched starts and nonzero blank
controls, and reports any endpoint exceeding the scalar limit as False.

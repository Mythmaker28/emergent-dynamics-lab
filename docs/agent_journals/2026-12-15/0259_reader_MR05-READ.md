# MR05-READ · independent four-history endpoint reader

Interactive reviewer, 15 December 2026 02:59–03:00 Europe/Paris. Start
and end at the integrator-provided PR43 mirror 614da968ed6bc36350ba62be75d0a09037d87c8e.
Read project state, scoped indexes, decisions, MR04 journal and proposed
MR05 schema. No Git operation, empirical observation or simulation.
Wrote research/verify_mr05.py and research/test_verify_mr05.py.

**HYPOTHESIS.** Equal and opposite early-order contrasts can cancel in
the pooled early effect while producing a nonzero interaction.
**WHAT WOULD FALSIFY THIS?** Failure of the constructed cancellation,
orientation, denominator or blank-control tests.

**OBSERVED.** Six synthetic tests passed with
`python -m unittest -v research.test_verify_mr05`. The cancellation fixture
has E = L = 0 and J = 4. E/L is left blank when L is zero. No test failures.
**INFERRED.** Conditional signs should accompany pooled effects.
The empirical archives and the applicability of the input schema remain
untested here.

**Handoff.** Run `python -I -S research/verify_mr05.py` from repository
root once all six archives exist. The CSV reports global-on lag 16 in native
concentrations for E1, E2, E, L and J, with E/L as a signed fraction.

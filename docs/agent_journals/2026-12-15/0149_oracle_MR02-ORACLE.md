# MR02-ORACLE · scalar first-step check

Interactive reviewer, 15 December 2026 01:49–01:50 Europe/Paris. Start at the targeted
PR43 mirror of 775c3044c6284b45c9c6ac3f4e2bf7c777e6bc23. End with two new files and
this journal awaiting the integrator's commit on the same branch. No remote writes.

Read AGENTS, charter, scoped state/decisions/indexes, MR01 journal/manifest/results,
PR35 sc_mcm and scaffold engines and MR00 checkpoint. Wrote research/mr02/oracle.py
and test_oracle.py. Reproduce with python -m pytest -q research/mr02/test_oracle.py.
No MR02 observations. DEV seed 73125001 and constructed fixtures only.

**HYPOTHESIS.** With both Mf channels globally zero and unit gains, each live site
first writes the same concentration in both channels from N minus c minus the
living-set mean uptake. A scalar four-face calculation predicts uptake and that
mean before any native step.

**OBSERVED.** Seven tests passed. These include seam gradients, opposite toggles,
one or no live sites, writing off, and rejection of residual memory or changed gains.
No failures. **INFERRED.** The predicted identity is supported on these controls
only. A local uptake change can still alter the shared average or its membership.

**WHAT WOULD FALSIFY THIS?** A cellwise discrepancy above the frozen float64
criterion in uptake or memory, or a mismatch in living-set average. The oracle
does not apply beyond the first globally erased update. Handoff to integrator
for the prospective first-step comparison before interpreting later residuals.

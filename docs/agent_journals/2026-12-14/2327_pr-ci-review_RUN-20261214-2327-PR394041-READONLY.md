# RUN-20261214-2327-PR394041-READONLY — PR and CI evidence review

## Identity and time

Role: independent read-only PR/CI reviewer (subagent `memory_context_check`).
Run ID: `RUN-20261214-2327-PR394041-READONLY`.
Start: exact first-tool time was not sampled; the first explicit clock sample was 2026-12-14 23:27:54 UTC, after the initial metadata/context reads.
End of evidence retrieval and journal assembly: 2026-12-14 23:31:36 UTC.
Scope: inspect PRs #39, #40, #41; current state, actual CI, changed paths and review/integration limitations. No experiment, test, remote edit or merge authorized by this subtask.

Starting Git state: parent supplied main `3e0e13b71c976d6dcf9602310084c908b8885541`; all three PR base SHAs matched it.
Ending Git state: direct `GET git/ref/heads/main` still reports `3e0e13b71c976d6dcf9602310084c908b8885541`. All PRs remain open and unmerged, at the exact heads recorded below.
No repository checkout was modified. Only scratch review outputs were created for the parent integrator.

## Operating-contract reading and deviations

`AGENTS.md` was fetched first, in the same independent batch as PR metadata. PR metadata was therefore fetched before the remaining context order completed; no patch execution, file mutation, experiment or remote action occurred.
Then fetched in order: `docs/RESEARCH_CHARTER.md`, `docs/PROJECT_STATE.md`, `docs/DECISION_LOG.md`, `docs/EXPERIMENT_INDEX.md`, `docs/RUN_INDEX.md`; then the newest main journal (2026-10-28 PR integration) and the last pilot manifest/report.
The long PROJECT_STATE and DECISION_LOG histories were inspected through rendered excerpts/headings and selected current tail sections, not reread exhaustively; fetched full contents were retained in session scratch state. No scientific re-audit is claimed.

Last-experiment context:
`docs/individuation/ROUTE_E_PILOT_READINESS_00_MANIFEST.json` and
`docs/individuation/ROUTE_E_PILOT_READINESS_00_REPORT.md`.
No raw world files, engines or prospective seed families were opened or run.

## Lock

Interactive read-only review, not a scheduled scientific run. No runtime lock acquired, changed or released. No shared working-copy or active-run state was touched.

## Actions and important reads

1. Read the operating context and main's latest journal.
2. Read get_pr_info, raw REST pull metadata and combined discussion/review timelines for #39/#40/#41.
3. Read complete returned per-file PR patches; inspected code, tests, YAML and documentation diffs.
4. Enumerated current-head workflow runs and check runs; all calls were GET.
5. Read both latest #41 primary-repro job logs and the PR job's step conclusions.
6. Read main's `.github/workflows/nasi-ci.yml`, `Makefile`, `Dockerfile`, and `docs/TEST_STATUS.md`.
7. Re-read the live main reference.
8. Wrote the sibling read-only review report and compact evidence snapshot in scratch for parent integration.

Important branch paths: pyproject.toml (#39); edlab/runtime_lock.py, edlab/cli.py, tests/test_runtime_lock.py, tests/test_cli_git_scope.py, README.md, docs/RUN_INDEX.md and its journal (#40); .github/workflows/nasi-ci.yml, docs/RUN_INDEX.md and its journal (#41).

Changed repository files: none. Tests, simulations, workflows dispatched/rerun: none. Remote writes: none.

## Reproducible reads

Using authenticated GitHub read access:
- `GET /repos/Mythmaker28/emergent-dynamics-lab/pulls/{39,40,41}`
- `GET /repos/Mythmaker28/emergent-dynamics-lab/pulls/{n}/files` (connector paginated patch fetch)
- `GET /repos/Mythmaker28/emergent-dynamics-lab/actions/runs?head_sha=<exact-head>&per_page=100`
- `GET /repos/Mythmaker28/emergent-dynamics-lab/commits/<exact-head>/check-runs?per_page=100`
- `GET /repos/Mythmaker28/emergent-dynamics-lab/actions/jobs/128522195857/logs`
- `GET /repos/Mythmaker28/emergent-dynamics-lab/actions/jobs/128522181276/logs`
- `GET /repos/Mythmaker28/emergent-dynamics-lab/git/ref/heads/main`

Exact heads: #39 `96d5c6f073d6c6e7d384285a8733db42e68d097d`;
#40 `39629b8776aa794149d134f985439e97ab93beb1`;
#41 `dfd5fdc830c23fc2acc25a67dd2a503fc2e5a2d8`.

## OBSERVED

All three are open, unmerged, mergeable=true, mergeable_state=clean. #40 is draft.
#39 and #40 each have two successful current-head workflows / six successful check runs; #41 has two / eight.
All returned combined comment/review timelines are empty.
#39's complete patch contains exactly one dependency line; the body's promised journal commit is absent.
#40 changes two tooling functions and adds 19 pytest cases, plus documentation.
#41 adds primary reproduction CI; both directly read latest primary-repro logs report reproduction OK and canonical PASS.
The primary-repro logs describe committed-data deterministic reproduction, not new world simulation.
The read CI entry points do not invoke the full pytest tests/ suite.
Historical documentation records eight residual pytest failures with SciPy; no fresh pytest result was produced here.

## INFERRED

No currently observed textual conflict or failing narrow CI explains why #39/#41 remain open.
This is not proof that all merge policies are satisfied: branch protections were not queried.
The top-of-table RUN_INDEX edits in #40/#41 can require reconciliation if integrated in succession; currently each is clean against unchanged main.
Green narrow checks cannot validate #40's new pytest cases or certify the entire package suite.

## HYPOTHESIS

The pending work is primarily review/integration and validation coverage rather than a currently failing GitHub workflow.
This is a repository-state interpretation, not a claim about the owner's intentions.

## WHAT WOULD FALSIFY THIS?

A changed head/base, a newly failed current-head check, a newly recorded review, or evidence that a read CI command actually invokes the complete pytest suite would require updating this snapshot.
A second actual file/commit in #39 would falsify the missing-bookkeeping observation.
A rerun producing different failure counts would replace, not retroactively alter, the dated historical pytest record.

## Failures and dead ends

Some long context-file tool outputs were truncated; scoped sections were inspected from retained response objects. No full independent historical science audit is claimed.
No claims about local fail-before tests, cross-machine hash causes, or all 32 historical #41 jobs were upgraded to independently verified observations.
No branch-protection or administration APIs were queried.

## Decisions and unresolved risks

Keep all three PRs untouched; parent is preparing a separate review/proposal draft from main.
Preserve the distinction between clean mergeability, green narrow CI and a passing full test suite.
Missing #39 journal/index bookkeeping, #40 draft/review state and residual suite failures remain open.
No new scientific authorization, pilot, null, threshold or substrate decision was made.

## Handoff

Active experiment for this review: NONE.
Exact next authorized action: parent integrator incorporates this dated PR/CI evidence and this unique journal into the separate documentation/proposal draft, without merging #39/#40/#41 or running experiments.


## Note de rattachement documentaire

Ce journal a été intégré à la branche de reprise du 15 décembre. Les comptes rendus frères cités ci-dessus désignent les fichiers de travail intermédiaires du réviseur ; leurs conclusions utiles sont reprises dans `docs/REPRISE_2026_12_15.md`. Ils ne constituent pas des résultats expérimentaux supplémentaires.

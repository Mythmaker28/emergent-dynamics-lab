# AUTO-20261226-0912-READMEBASH — journal

role: auto-backlog agent `claude` (Claude Code cloud session), started by the scheduled
Routine Sweeper of `ai-credit-sweeper` (slot T_MINUS_12H); documentation-only change

run ID: `AUTO-20261226-0912-READMEBASH`

start/end: 2026-12-26 09:12Z / 2026-12-26 09:29Z (journal finalized; the commit, the push,
the pull request, the lock release and the backlog closure follow, in that order)

starting Git state: `main` at `3e0e13b71c976d6dcf9602310084c908b8885541`, clean; work branch
`auto/readme-bash-repro` created from it

ending Git state: `auto/readme-bash-repro` = `3e0e13b` + `f7c4359` (README) + `b149a93` (this
journal and the `docs/RUN_INDEX.md` row) + the commit that adds OBSERVED 7 to this journal;
`main` still at `3e0e13b`

assigned scope: the `ai-credit-sweeper` auto-backlog task, verbatim: "Ajouter au README, sous
le bloc PowerShell (README.md:24-30), un bloc bash équivalent et la commande de reproduction
phare avec REPRO_OUT vers un répertoire temporaire (sans REPRO_OUT, la commande de
release/README_RELEASE.md:18 réécrit 7 fichiers suivis), sans modifier release/ (H5 de
ROADMAP.md, PR #36) — fini quand : dans un clone Linux neuf, le bloc copié tel quel installe
le paquet, validate-forces et nulls sortent en 0, la reproduction affiche « PRIMARY
REPRODUCTION: OK » et git status --short reste vide". No code, data, parameter, experiment,
decision or scientific result changes.

## Authority

Step 4 of the Routine Sweeper task: do one task of the `ai-credit-sweeper` auto-backlog under
its `AUTONOMOUS_MODE.md` rules. The routine's runner step ended `BLOCKED`, not
`REFUSED_BY_PLATFORM`, which is the only outcome that skips step 4. The task (`BACKLOG.md`
line 47 on `auto-backlog`) was reserved in `54ab660`, committed 09:12:31Z and pushed.
`AUTONOMOUS_MODE.md` allows a self-merge of a documentation-only change only when the test
suite is green. It is not (OBSERVED below; `docs/TEST_STATUS.md`), so the pull request is left
for the owner's review.

## Lock

`AGENTS.md` requires the scheduled-run lock before a scheduled run changes files. Acquired at
09:12:48Z, before the README edit:

```bash
python3 -m edlab.runtime_lock acquire --run-id AUTO-20261226-0912-READMEBASH \
  --task-identity auto-backlog-claude-readme-bash-repro \
  --starting-head 3e0e13b71c976d6dcf9602310084c908b8885541
```

`--experiment` was left at its default, `NONE`. The lock file is git-ignored and local to this
ephemeral clone, so it does not guard the owner's working copy; a concurrent push is rejected
by GitHub as non-fast-forward, not overwritten. It is released with
`python3 -m edlab.runtime_lock release --run-id AUTO-20261226-0912-READMEBASH` after the push
of this journal.

## Actions

1. Read `AGENTS.md`, `README.md`, `pyproject.toml`, `.gitignore`, `requirements-lock.txt`,
   `release/README_RELEASE.md`, `release/ENVIRONMENT.md`, `docs/TEST_STATUS.md`,
   `edlab/cli.py` (`validate-forces` and `nulls` only print), the head of
   `reproduction/primary.py` (`REPRO_OUT` at line 23; numpy and matplotlib only), `ROADMAP.md`
   H5 (line 160), `docs/RUN_INDEX.md`, the journal of `AUTO-20261028-0300-PRMERGES`, and the
   diffs of open pull requests #40 and #41. `docs/RESEARCH_CHARTER.md`, `docs/PROJECT_STATE.md`,
   `docs/DECISION_LOG.md` and `docs/EXPERIMENT_INDEX.md` were read (heads, and a search for
   `README`, `REPRO_OUT`, `reproduction.primary`, `README_RELEASE` and `release/`) only after the
   README edit, out of the order `AGENTS.md` requires. The search found nothing; no decision or
   state entry bears on the README setup section, and this run changes no state they record.
2. Added to `README.md`, after the PowerShell block (lines 24-30), a sentence (line 32), a bash
   block (lines 34-41) and a paragraph (line 43). The block has the PowerShell block's five
   steps, with `python3` and `.venv/bin/python`, then the primary reproduction of
   `release/README_RELEASE.md` with `REPRO_OUT="$(mktemp -d)"` and `--check`. The paragraph
   says what the reproduction prints, why `REPRO_OUT` is set, and where the known test
   failures are listed. Committed as `06d31f6`, then amended, before any push, to `f7c4359` to
   correct the order of the two printed lines (Failures and dead ends); the block is the same
   in both. `release/` is unchanged.
3. Ran the block as copied, in fresh clones of `06d31f6`, with Python 3.13.18 and with Python
   3.11.18 (OBSERVED 1-3).
4. Negative control: the reproduction without `REPRO_OUT`, in another fresh clone (OBSERVED 4).
5. Pushed `f7c4359` and ran the block again in a fresh clone from GitHub (OBSERVED 5).
6. Checked the textual merge with the open pull requests that touch `README.md` or
   `docs/RUN_INDEX.md` (OBSERVED 6).
7. Wrote this journal and the `docs/RUN_INDEX.md` row, committed as `b149a93` and pushed.
8. Checked the textual merge of `b149a93` with open pull requests #40, #41, #42 and #43, and
   of `main` with each of them (OBSERVED 7); recorded the result in this journal.

Files changed: `README.md`, `docs/RUN_INDEX.md`, this journal.

## Reproducible commands

Environment: Linux; `python3` is Python 3.13.18 (`/usr/local/bin/python3`). For the Python
3.11 run, a directory holding a `python3` symlink to `/usr/bin/python3.11` (3.11.18) was put
first on `PATH`. No SciPy, no lockfile: the block installs only what `pyproject.toml` declares.

The block, as copied, in a fresh clone. The loop runs each line of the only
```` ```bash ```` block of `README.md` with `bash -c` and prints its exit status:

```bash
git clone --no-local --branch auto/readme-bash-repro <repository> edlab-fresh
cd edlab-fresh
awk '/^```bash$/{f=1;next} f&&/^```$/{exit} f' README.md > ../block.sh
while IFS= read -r line; do
  [ -z "$line" ] && continue
  bash -c "$line"; echo "== exit=$? :: $line"
done < ../block.sh
git status --short
```

`<repository>` was this clone for OBSERVED 1-2 (at `06d31f6`) and
`https://github.com/Mythmaker28/emergent-dynamics-lab.git` for OBSERVED 5 (at `f7c4359`).

Negative control, in another fresh clone, with the Python 3.13 venv of OBSERVED 1:

```bash
<venv>/bin/python -m reproduction.primary --check   # no REPRO_OUT, as release/README_RELEASE.md:19
git status --short
```

Merge check:

```bash
git fetch origin auto/sweeper-hygiene-20261030 auto/primary-repro-ci
git merge-tree --write-tree <this branch> origin/auto/sweeper-hygiene-20261030
git merge-tree --write-tree <this branch> origin/auto/primary-repro-ci
```

For OBSERVED 7, with `<base>` = `b149a93`, then `3e0e13b` (`main`):

```bash
git fetch origin research/memory-restoration-design-20261215 research/memory-restoration-00-20261215
for b in auto/sweeper-hygiene-20261030 auto/primary-repro-ci \
         research/memory-restoration-design-20261215 research/memory-restoration-00-20261215; do
  git merge-tree --write-tree --name-only <base> origin/$b; echo "exit=$?"
done
```

## OBSERVED

1. Fresh clone of `06d31f6`, Python 3.13.18; pip installed numpy 2.5.5, matplotlib 3.11.2,
   pytest 8.4.2 and no SciPy. Exit codes: `venv` 0, `pip install` 0, `pytest -q` 1
   (**1,472 passed, 23 failed, 22 skipped**, 171 s), `validate-forces` 0, `nulls` 0,
   reproduction 0 (22 s). The reproduction printed
   `--check: OK (all values within tolerance point=0.06 ci=0.08).` and then, as its last line,
   `PRIMARY REPRODUCTION: OK (conclusions reproduced).` `git status --short`: empty (0 lines).
2. Fresh clone of `06d31f6`, Python 3.11.18; numpy 2.4.6, matplotlib 3.11.2, pytest 8.4.2, no
   SciPy. Same exit codes; `pytest -q` **1,472 passed, 23 failed, 22 skipped** (174 s); the
   same two lines; `git status --short` empty.
3. The 23 failing node IDs are the same in 1 and 2. Sixteen raise
   `ModuleNotFoundError: No module named 'scipy'` (`tests/test_scaffold.py` 7,
   `tests/test_multistable_phenotype.py` 5, `tests/test_motile_polar.py` 2,
   `tests/test_chemotaxis.py` 2). Seven are the Route E tests
   (`tests/test_route_e_beacon_verifier.py` 5,
   `tests/test_future_route_e_pre_run_integration_00.py` 2), which receive
   `configuration_error` ("no verifier supplied ..."). This is the result
   without SciPy that `docs/TEST_STATUS.md` records on `8c08e9c`. The printed reproduction
   values are identical in 1 and 2: deep checkpoint h1 R² +0.888 [+0.837, +0.958], h2
   −0.239 [−0.785, +0.318]; track survival 36/36, 0 switches; gate h1 CERTIFIED True, gate h2
   NOT ESTABLISHED True. The reported sha256 of `primary_results.json` differs (`8c02e085…` in
   1, `c1768f6b…` in 2).
4. Negative control, fresh clone of `06d31f6`, Python 3.13 venv of 1, without `REPRO_OUT`:
   exit 0, the same printed values and the same two lines, then `git status --short` lists 8
   modified tracked files in `reproduction/outputs/`: `fig_gate_summary_v4.png`,
   `fig_h1_certification_v4.png`, `fig_h2_deepturnover_v4.png`, `fig_longitudinal_v4.png`,
   `primary_arrays.npz`, `primary_figure.png`, `primary_manifest.json`,
   `primary_results.json`. `primary_table.csv` and `synthesis_table.tex` are unchanged.
5. Fresh clone from GitHub of the pushed `f7c4359`, Python 3.13.18; numpy 2.5.5, matplotlib
   3.11.2, pytest 8.4.2, no SciPy. Same exit codes as in 1; `pytest -q` **1,472 passed,
   23 failed, 22 skipped** (160 s), the same 23 node IDs; the same printed values and two
   lines; `primary_results.json` sha256 `8c02e085…`, as in 1; `git status --short` empty.
6. `git diff 06d31f6 f7c4359`: one line, the paragraph under the block. `git merge-tree
   --write-tree` of `f7c4359` with #40 (`auto/sweeper-hygiene-20261030`, draft, head
   `39629b8`) and with #41 (`auto/primary-repro-ci`, head `dfd5fdc`): exit 0, no conflict,
   for both. #40 adds a "POSIX shell:" block above the PowerShell block, with
   `pip install -e '.[dev]' 'scipy==1.15.3'` and without the reproduction; merged with this
   branch, `README.md` would hold both shell blocks. #40, #41, #42 and #43 each add a
   `docs/RUN_INDEX.md` row. #39 (`auto/declare-scipy`) changes `pyproject.toml` only.
7. `git merge-tree --write-tree` of `b149a93` (`f7c4359` + this journal and the
   `docs/RUN_INDEX.md` row) with the heads of #40 (`39629b8`), #41 (`dfd5fdc`) and #42
   (`research/memory-restoration-design-20261215`, draft, `53ebb83`): exit 1 for each, with
   one conflict, in `docs/RUN_INDEX.md`. Each of the three has `3e0e13b` as its merge base with
   `main` and merges with `main` without conflict (exit 0). #43
   (`research/memory-restoration-00-20261215`, draft, `1fbccda`) has `e17f431` as its merge
   base with `main` and already conflicts with `main` (exit 1), in `docs/DECISION_LOG.md`,
   `docs/EXPERIMENT_INDEX.md`, `docs/PROJECT_STATE.md` and `docs/RUN_INDEX.md`; merged with
   `b149a93`, it conflicts in the same four files and no other.

## INFERRED

- The block meets the task's criterion on Linux with Python 3.11, the minimum that
  `pyproject.toml` declares, and with Python 3.13: it installs the package, `validate-forces`
  and `nulls` exit 0, the reproduction prints `PRIMARY REPRODUCTION: OK`, and
  `git status --short` stays empty.
- The task's "7 fichiers suivis" was counted on another numpy build. The journal of PR #41
  records `primary_arrays.npz` as byte-identical under the lockfile's numpy 2.2.6, while numpy
  2.5.5 rewrites it here. How many tracked files the release command rewrites depends on the
  build; with `REPRO_OUT` it is zero on both builds tested. The README says the files "can"
  be listed as modified and gives no count.
- The two `primary_results.json` hashes in 3 come from different numpy builds, and runs 1 and
  5, on the same build, give the same hash. `release/ENVIRONMENT.md` claims byte-identical
  CSV/JSON only on the same numpy build, so this agrees with it. The cause of the difference
  was not investigated.
- Without SciPy, `pytest -q` exits 1 with the 23 failures above; the paragraph points to
  `docs/TEST_STATUS.md`, which lists them with their causes. If #39 is merged, the same block
  installs SciPy and should give the 8 failures recorded there with SciPy (not run).

## HYPOTHESIS

- The block works the same on macOS with Python 3.11 or later; only Linux was run.

## WHAT WOULD FALSIFY THIS?

- A fresh Linux clone with Python 3.11 or later in which a line of the block other than
  `pytest -q` exits non-zero, the reproduction does not print `PRIMARY REPRODUCTION: OK`, or
  `git status --short` is not empty after the block.
- A numpy or matplotlib release, resolved by `pip install -e '.[dev]'`, that moves the
  reproduced values beyond the `--check` tolerance; `--check` would then fail.

## Failures and dead ends

- The first wording of the paragraph said that the reproduction prints
  `PRIMARY REPRODUCTION: OK` and then `--check: OK`. The runs print `--check: OK` first and
  `PRIMARY REPRODUCTION: OK` last. Corrected before the push by amending `06d31f6` into
  `f7c4359`.
- The state files listed in `AGENTS.md` (Actions 1) were read after the README edit instead of
  before it.

## Decisions

- A new pull request from `main` rather than a change to draft PR #40, which belongs to
  another run and is not in the backlog.
- The bash block has the same install as the PowerShell block ("équivalent"): no lockfile and
  no SciPy. The reproduction needs neither (`release/ENVIRONMENT.md`; OBSERVED 1-2). Declaring
  SciPy is ROADMAP H1 (PR #39), out of scope.
- `--check` on the reproduction line: one command runs the reproduction and compares it with
  `reproduction/EXPECTED.json`, which `release/README_RELEASE.md:18-19` does in two.
- `release/` not modified, as the task requires.
- No self-merge: the suite is not green.

## Unresolved risks

- Overlap with PR #40: if both are merged, `README.md` has two shell blocks for the same steps.
  If #40 is merged first, keep its POSIX block and add to it only this pull request's
  reproduction line and paragraph; if this one is merged first, #40 should drop its block or
  fold its `'scipy==1.15.3'` into this one.
- `docs/RUN_INDEX.md`: this pull request, #40, #41, #42 and #43 each add a row at the top of
  the table. Merged with #40, #41 or #42, this branch conflicts there and nowhere else
  (OBSERVED 7); keep every row, newest first. #43 already conflicts with `main` in the four
  `docs/` files of OBSERVED 7, this pull request aside.
- pip resolved numpy 2.4.6 or 2.5.5 and matplotlib 3.11.2 on 2026-12-26; later releases could
  change the reproduced values, and `--check` would report it.
- macOS was not run.

## Handoff

Run tests: the complete suite in fresh clones without SciPy, 1,472 passed, 23 failed,
22 skipped, on Python 3.13.18 (twice, the second time from GitHub at `f7c4359`) and on
Python 3.11.18; the 23 are the known failures without SciPy of `docs/TEST_STATUS.md`. No test
or code file changed.

Active experiment: none (the lock reports `NONE`). No outputs to index: the verification runs
wrote only to temporary directories outside the repository. `docs/PROJECT_STATE.md`,
`docs/EXPERIMENT_INDEX.md` and `docs/DECISION_LOG.md` are unchanged: no project state,
experiment state or scientific decision changed.

Next exact action: the owner reviews the pull request of `auto/readme-bash-repro` and, if
accepted, merges it, then reconciles `README.md` with PR #40 as described under Unresolved
risks.

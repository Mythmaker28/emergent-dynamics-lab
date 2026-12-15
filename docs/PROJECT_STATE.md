# Project State

## 2026-12-15 · V3 review candidate handed to author; bounded passes closed

[Final French handoff](../paper/memory-restoration-v3/FINAL_HANDOFF_FR.md) · [Evidence](../paper/memory-restoration-v3/FINAL_DELIVERY.json) · [Journal](agent_journals/2026-12-15/1558_integrator_SCHED-20261215-1655-007.md). At passage 7/10 the exact archive recovered from private storage matches 251/251 Git blobs and internal hashes; 165 tests and four audits pass after fresh extraction. Claude's final closure at `907dc39effd43251292e181c1e47cb247ad702ce` agrees with a rerun of his X5 reader (8/8 commits, 115/115 numbers); the older JSON is stale. No scientific payload changed. Author review/explicit responsibility and code/data reuse terms remain deposit blockers. No V4 or new simulation; final next action belongs to Tommy.


## 2026-12-15 · V3 archive is deterministic and self-auditing

[Archive audit](../paper/memory-restoration-v3/ARCHIVE_AUDIT.json) · [Release](../paper/memory-restoration-v3/RELEASE.md) · [Journal](agent_journals/2026-12-15/0811_integrator_SCHED-20261215-0811-006.md).
The source/data ZIP now uses stable internal upload names and is checked for
safe paths, unique sorted members, fixed timestamps, exhaustive hashes, exact
V2 provenance and the 250 MB cap. A fresh extraction exposed one real fallback
bug in the package builder; it was fixed and covered by a regression test.
Claude's independent continuity reader at commit `e90910c4` found all 115 V2
numbers and the central caveats, but identified five missing historical commit
citations, two missing V2 registries, an abbreviated scope boundary and an
incomplete disclosure. Those points are corrected and protected by 20
continuity anchors; there is no numerical disagreement. Archive 10 has 252
members, 10,228,880 bytes and SHA-256 `e30b5d8c...`.
All 251 payload hashes, four audit gates and 165 tests pass after extraction.
No simulation, world, parameter, physics or scientific result changed.

## 2026-12-15 · V3 continuity and delivery package made standalone

[Provenance](../paper/memory-restoration-v3/provenance/v2-deposited/README.md) · [Release audit](../paper/memory-restoration-v3/RELEASE_AUDIT.json) · [Candidate metadata](../paper/memory-restoration-v3/ZENODO_METADATA.json) · [Journal](agent_journals/2026-12-15/0707_integrator_SCHED-20261215-0707-005.md).
The exact deposited V2 manuscript source and licence map are now packaged as
isolated continuity inputs. The V2--V3 audit runs without a second download.
The metadata gate permits only the known V2, V1 and concept DOIs and records no
V3 DOI or upload authorization. Integrity passes with two explicit blockers:
author approval and unresolved reuse terms for later bundled code because no
root repository licence exists. Review archive 09 passes 249 hashes and 161
tests after extraction. No simulation, world, parameter or physics change.

## 2026-12-15 · independent MR05--06 arbitration integrated

[MR06](../results/memory-restoration-06/paired-01/README.md) · [Claim audit](../paper/memory-restoration-v3/CLAIM_AUDIT.json) · [Journal](agent_journals/2026-12-15/0611_integrator_SCHED-20261215-0611-004.md).
Claude's raw-pattern review at commit `f172a886` independently confirms MR05
and MR06. A separate recalculation from the committed CSVs confirms that all
12 earlier-comparison signed errors are positive (+0.6307% to +2.3860%),
whereas middle errors span -0.3412% to +1.3005%. Nine of ten frozen accuracy
failures occur in worlds 104--106; no cause is inferred from six reused
backgrounds. The manuscript and 29-claim gate now preserve this structure.
MR05 and MR06 exact replays pass. No new simulation, world or physics.

## 2026-12-15 · V3 claim-to-source and figure gate complete

[Claim audit](../paper/memory-restoration-v3/CLAIM_AUDIT.json) · [Release](../paper/memory-restoration-v3/RELEASE.md) · [Journal](agent_journals/2026-12-15/0509_integrator_SCHED-20261215-0509-003.md).
A standard-library reader independent of the MR modules recalculated 24 new-paper claims from the committed MR01--06 CSV files; all manuscript anchors pass. Seven included PNGs have valid headers, dimensions and recorded SHA-256 digests. The 28-page PDF and 241-file review archive 07 pass 155 tests after fresh extraction. No simulation, world, parameter or physics change.

## 2026-12-15 · deposited V2 reconciled with V3 draft

[Audit](../paper/memory-restoration-v3/V2_TO_V3_AUDIT.json) · [Release](../paper/memory-restoration-v3/RELEASE.md) · [Journal](agent_journals/2026-12-15/0404_integrator_SCHED-20261215-0404-002.md).
The official Zenodo V2 tar MD5 `8a547eb5` and all internal hashes passed. Ten historical claim boundaries and six numerical groups now pass against the exact deposited TeX. Five regressions from the August antecedent were corrected. Review archive 06 has 238 files and 153 passing tests. No simulation or physics change.

## 2026-12-15 · MR06 complete · held-out two-rate prediction rejected at 1%

[Results](../results/memory-restoration-06/paired-01/README.md) · [Handoff](../paper/memory-restoration-v3/README.md) · [Journal](agent_journals/2026-12-15/0310_integrator_SCHED-20261215-0310-001.md).
Source 475b3510, freeze 45cc6f3c, observations a300402b. All 24 held-out contrasts had the predicted positive sign, but only 14/24 met the frozen 1% relative-error limit. 149 tests and the extracted 235-file review archive passed. No new world or physics. Next integrate Claude's independent review and complete the V2 textual reconciliation.

## 2026-12-15 · MR05 complete · V3 section 7.9

[Results](../results/memory-restoration-05/paired-01/README.md) · [Handoff](../paper/memory-restoration-v3/README.md) · [Journal](agent_journals/2026-12-15/0258_integrator_MR05-20261215.md).
Source 8efe61da, freeze 85c06465, observations 46d0f309. Common-ending criterion passed, geometric approximation failed. Next test an out-of-sample schedule prediction without refitting. No new worlds.

## 2026-12-15 · MR04 completed · English V3 under review

[MR04](../results/memory-restoration-04/paired-01/README.md) · [Handoff](../paper/memory-restoration-v3/README.md) · [Journal](agent_journals/2026-12-15/0231_integrator_MR04-20261215.md).
Source 1e2de0d, freeze 7bce226, observations d9bbd7a, paper 6732e39 plus X3b clarification.
Four reused backgrounds, eight dependent comparisons. Net interaction at lag 16 was 0.0787–0.1399% of the smaller component. MR03 raw-pattern check complete. Next, separate recency from order in a constructed control. No historical campaign reopened.

## 2026-12-15 · MR03 paired lot closed · V3 in author review

[MR03 results](../results/memory-restoration-03/paired-01/README.md) · [V3 handoff](../paper/memory-restoration-v3/README.md)
· [journal](agent_journals/2026-12-15/0204_integrator_MR03-20261215.md).
Source 88c8fb1, freeze df20ebc, observations 03e0eb7, report 0f50212, draft 50471d2.
Two reused and four new starts. Matching both external fields leaves 0.013–0.050% of the
erasure-only contrast on fresh starts at +16. The predicted negative sign failed.
Next action is an independent reconstruction using the archived patches.
Historical campaigns remain closed. No submission or publication authorized.

## 2026-12-15 · MEMORY-RESTORATION-02 · paired lot closed on PR43

Global memory erasure and one-time per-site nutrient averaging between LR and RL.
At +16, 0.385–0.417% of the matched erasure-only contrast remains with writing on.
The first residual is predicted from attractant and mean uptake. N differences arise again
after differential consumption. Both channels remain zero with writing off.
Two reused MR01 pairs, no new starts, no historical reruns.
[Results and commands](../results/memory-restoration-02/paired-01/README.md) · [manifest](../research/mr02/manifest.json)
· [journal](agent_journals/2026-12-15/0149_integrator_MR02-20261215.md).
Source f7adbd5, freeze 5749546, observations 2f79939.
Next design action is a matched N plus attractant equalization compared with N alone.
No causal claim about attractant from accounting alone.

## 2026-12-15 · MEMORY-RESTORATION-01 · paired lot closed on PR43

Two already seen MR00 starts, opposite spatial pulse schedules, local/global erasure and synthetic crossed controls.
Fast-channel discrimination within pairs survives total Mf erasure under normal writing.
With writing off, the slow channel retains a signed contrast after local damage only.
Post hoc signed accounting assigns about 99.6% of the direct writer contrast to N.
A controlled causal intervention on N remains untested. No new seeds or campaigns.
[Results and commands](../results/memory-restoration-01/paired-01/README.md) · [manifest](../research/mr01/manifest.json)
· [journal](agent_journals/2026-12-15/0116_integrator_MR01-20261215.md).
Source bef8d47, freeze b8c9c83, observations 4ea1885.
Next design action is a one-time paired nutrient equalization control with a sham.

## 2026-12-15 · MEMORY-RESTORATION-00 · exploratory lot closed on PR43

Two unforced C1c worlds, two writing regimes per world, paired intact/sham/local damage.
The observed fast-channel error falls by about 71% in both regimes. Most projected
narrowing without writing is reference drift. With writing, new input dominates the
damaged-site projection. Slow-channel signed projection varies by seed. These are
fixed sites, with no assigned history, functional or autonomous repair test.
[Results](../results/memory-restoration-00/pilot-01/README.md) · [commands](../research/mr00/README.md)
· [frozen manifest](../research/mr00/manifest.json) · [journal](agent_journals/2026-12-15/0053_integrator_MR00-20261215.md).
Source dce4c8d, freeze 5847fb1, observations 783f46d, interpretation 7d3c76d.
Next design action only: specify a paired-history discrimination control before any further lot.
Earlier delivery records below remain historical. No Route E or 03G authorization change.

## CURRENT DELIVERY ON THIS REVIEW BRANCH — 2026-09-05

EDL-ASTRA-FLAGSHIP-PAPER-01 delivers the complete bounded B article under `paper/causal-persistence-ownership-01/`. Scientific disposition: **FLAGSHIP_CLAIM_NOT_SUPPORTED_BUT_B_DELIVERED**. Fifty recorded primary worlds,21 admissible; causal erasure effect verified, local predictive-exclusion conjunction unmet. No absence-of-ownership, unique maintenance, life or heredity claim. Four internal reviews and clean-copy reconstruction are complete; this is not external peer review. No new worlds, no main merge, no submission or DOI. PR35 is the review vehicle. The historical research state below is not a new execution authorization. Next action: Tommy reads the article and decides whether to seek specialized-journal submission.

## CURRENT QUESTION

Can CORE V0 local particle laws produce auditable high phenotype continuity under low material retention, beyond tracker and static-flux artefacts?

## CURRENT WORK — Phases 0 and 1 DONE. Next: EXP-GT-HIERARCHY-00 (Phases 2-6). EXP-SC-01 still BLOCKED.

**PHASE 0 — SCOPE ADMISSION: QUALIFIED (D-061).** A SEPARATE controller; V4 is frozen and untouched.
An A/S/F decision is now INVALID unless admission returns ADMITTED.
**The hard part: an unresolved merge cannot be detected by LOOKING** -- two components 2 cells apart merge into
one blob and no amount of staring at it tells you it was two. That is what "below the resolution limit" MEANS.
**So admission is CAUSAL: a component is ATOMIC iff no proper sub-part can be cleanly ablated to a DIFFERENT
effect.** 10/10. It refuses the merged case V4 answered confidently, admits every valid case, and all four refusal
codes fire. **Audit of D-060: 12/12 ADMITTED, 12/12 correct -- the prospective claim STANDS and is now known to be
CALIBRATED as well as right.**
Three of my own bugs were caught by the certificate, and one nearly became a false scientific claim: atomicity
judged at a SINGLE phase compared clean sub-parts against a NULL baseline at the 6 phases where the whole ablation
is itself invalid, and refused four ordinary phase-shift nulls AND every cross-inhibitor circuit. I was one commit
from recording, as a finding, that the crown case is out of scope. **It is not.**
**AN ADMISSION CONTROLLER THAT REFUSES VALID CASES IS NOT CONSERVATIVE; IT IS BROKEN.**

**PHASE 1 — COMPONENT LIBRARY V2: QUALIFIED (D-062). THE WORLD CHANGED.**
One preregistered Game-of-Life cycle confirmed that GoL **cannot express** the three missing questions:
program != architecture (a memory bit is an eater that must be ADDED), feedback (guns are sources; no edge enters
any gun; mutual glider annihilation is symmetric so there is no latch), and a held-out implementation. The mission
forbids weakening the requirements to stay in Game of Life, so the world changed.

**SECOND GROUND-TRUTH WORLD: a spatially embedded BOOLEAN NETWORK.** Signals advance one cell per step, so
**PATH LENGTH IS DELAY**. The ontology, observability contract, admission layer and phase quotient carry over.

  * **1A PROGRAM != ARCHITECTURE.** Memory is a REGISTER with a self-loop; the op/src arrays are BIT-IDENTICAL
    across four programs. ACTIVE graph: 18/12/6/0 edges (program-dependent). **STRUCTURAL graph under a CONTEXT
    that opens the gates: 18/18/18/18 -- IDENTICAL.**
    THE FINDING: **structure behind a closed gate is NOT identifiable from single interventions.** It requires
    CONDITIONAL ones -- hold a context that opens the gates, then probe. A blind observer must DISCOVER the
    context cells, as the cells whose clamping has a PERMANENT effect: **the memory signature**. Context-discovery
    is a RUNG on the hierarchy ladder, not an oracle.
  * **1B FEEDBACK.** A one-step clamp of a register changes the output PERMANENTLY; the same clamp on a wire gives
    exactly ONE blip and is forgotten. **Transient in -> permanent out is the signature of a cycle.**
  * **1C HELD-OUT IMPLEMENTATION.** direct AND vs De Morgan: identical output traces, 3 cells differ, different
    microtrajectories, and the SAME measured graph and delay. Same A_TOPO/A_TAU/F, different M -- a perfect E1.

The qualification bar caught four of my own defects (an observation window shorter than the causal path; a decoy
that overwrote a channel; a delay edit that edited nothing; and a NON-VACUITY CHECK THAT WAS OFF BY ONE and
certified a silent no-op -- worse than none, because it looks like rigour).

**NEXT: EXP-GT-HIERARCHY-00 (Phases 2-6).** Protocol PREREGISTERED and frozen in
`docs/HIERARCHICAL_DISCOVERY_PROTOCOL.md`. **NOT STARTED.** The observer has still never been asked to discover a
hierarchy it was not told the shape of. **EXP-SC-01 remains BLOCKED behind it.**

## CURRENT SUBSTRATE

**NONE — scaffold+internal-network RETIRED at R8-B (D-046).** Nine substrates, nine negatives. Nothing promoted.

**EXP-SC-00B QUALIFIED prospectively** at beta=0.10 on unseen seeds: **O1** (scaffold coheres with the internal
network OFF), **O2'** (every internal state viable -- size DIFFERS across states and is reported, not thresholded),
**O3** (internal fields alone create no entity), and **O4': r_partial = +0.521, p < 0.0005, n = 96** -- the internal
state predicts **FUTURE uptake after controlling for mass, radius, density and size**. That is the strongest causal
result this project has produced: identity is efficacious and is not a proxy for morphology.

**R8-A PASS** (ratio 2.12, margin 2.0). **R8-B FAIL** (accuracy 0.286 vs chance 0.083; required chance+0.25 = 0.333).
3.4x chance is a real signal and does not meet the preregistered bar. **The bar was not moved.**

**CAUSE: within-entity drift (0.394) is nearly half the between-entity distance (0.836).** The internal organizations
are diverse but **NOT temporally stable** -- they coarsen and rearrange while the material is replaced.
**Identity exists here; it does not persist.**

**NEXT REQUIREMENT (declared, not yet built): the internal organization must be PINNED, not merely multistable.**
Lowering `D_int` now would be tuning-after-failure on the exact parameter the failure points to, and is FORBIDDEN.
The pinning mechanism must be declared in a new protocol before it is run.

**D-044 stands unchanged under its original O2. It is NOT reinterpreted.** Its O2 was mis-specified (size-invariance
contradicts an uptake coupling by construction, D-045) -- which is why EXP-SC-00B re-qualified prospectively with
O2' (viability) on entirely fresh seeds.

EXP-SC-00 passed **O1** (scaffold coheres with the internal network OFF: PR 0.133, Rg 2.36), **O3** (internal fields
alone create zero entities) and **O4** (flipping the internal state changes FUTURE uptake by 13-28%; the beta=0
control changes it by 0.0% -- identity is causally efficacious, not decorative). It **failed O2** at every beta in the
declared grid on unseen seeds: entity Rg varies across internal states by 1.83-4.12 cells (tol 1.5), and at the
weakest coupling O2 AND O4 both fail -- **no coupling strength makes identity efficacious while leaving localization
invariant.**

**THE FINDING (third instance of one pattern): separating the DEGREES OF FREEDOM is not enough -- the COUPLINGS must
be separated too.** EXP-MA-00 shared the *transport flux*; EXP-SC-00 shares the *mass balance* (uptake feeds growth;
growth feeds the scaffold). **Any next substrate must couple identity to a behaviour that does NOT feed the
scaffold's mass balance** -- motility *direction*, oscillation *phase*, or response to an external probe. Not uptake.

**Gates (binding): R7 -> R8-A -> R8-B -> R8-C -> GATE-0 -> law map** (`docs/R8_GATES.md`,
`docs/CAUSAL_METHODOLOGY.md` R1-R8), plus the EXP-SC-00 orthogonality qualification O1-O4 for any
scaffold+internal architecture. Every metric must pass synthetic must-pass AND must-fail cases before use.

EXP-MA-00: in the frozen domain, **localization and multistability are mutually exclusive** — the laws that localize
have mixed droplets (demixing 0.043/0.008), every genuinely demixed law fails R7, and **0/32 are both**. On the R7
survivors, R8-A = 1.31-1.42 (need > 2.0) and R8-B = 0.15-0.19 (chance 0.12), both FAIL — and the built-in `lam = 0`
NEGATIVE CONTROL fails identically, so the demixing term is **inert** wherever entities exist. Cause: cohesion
(shared attractant) and demixing (mutual repulsion) **compete for the same flux**. GATE-0 was never authorized.

**Seven substrates, seven negatives. Nothing promoted.**

**Gates (binding): R7 localization -> R8-A diversity -> R8-B predictive identity -> R8-C causal identity -> GATE-0 ->
law map** (`docs/R8_GATES.md`, `docs/CAUSAL_METHODOLOGY.md`). Every metric must pass synthetic must-pass AND
must-fail cases before use.

**What EXP-MA-00 points to (not a patch, a different substrate):** cohesion and internal structure must ride on
**different, non-competing degrees of freedom**, so that structuring the interior costs the entity no cohesion.

## SUPERSEDED GATE-0 failed on all three frozen laws: the joint-scrambled cargo
(everything preserved, only positions permuted) re-established as often as the intact aggregate — 42.5 % vs 45.0 %,
37.1 % vs 37.1 %, 26.9 % vs 23.1 %; Holm McNemar p = 1.000 throughout. PLACEBO = 0 % in all three laws, so the
non-entity control would have "passed" all three: the Gray-Scott false positive exactly reproduced.

**Retired:** chemotaxis (D-040), motile polar (D-037), Gray-Scott (D-035), Flow-Lenia (D-027), Particle Dynamics
(D-021). Six substrates, six negatives, nothing promoted.

**Gate order (binding, `docs/CAUSAL_METHODOLOGY.md` R1-R8):
R7 localization -> R8 distinguishability -> GATE-0 load-bearing organization -> law map.**

**R8 is the lesson of the last two deaths.** An entity that self-assembles from noise (which R7 rewards) will
re-assemble from a scrambled lump — so R7 and GATE-0 are in structural tension. And a substrate whose entities are
all interchangeable cannot support individuality at all: "the same individual re-established" has no truth
conditions when there is only one kind of thing. **Any next substrate must first demonstrate many mutually
distinguishable entity configurations, with the entity NOT the unique attractor of generic matter.**

## CURRENT CORE VERSION

`CORE V0`, code version `0.1.0`.

## VALIDATED COMPONENTS

- Repaired implementation plus EXP02, alias-intervention, EXP03-A/B/C, EXP-REF-01, the Flow-Lenia core + field stack, EXP-FL-01 map #1/#2, and the tracer sensitivity check: 101 tests pass.
- Deterministic engine and multi-step diagnostic-ID permutation fixture.
- Scalar and independent vectorized force paths on 32 controlled worlds.
- Periodic detector, ID/order/translation-invariant phenotype fixtures.
- Geometry/size tracker with explicit lifecycle and ambiguity events; no P/M association gate.
- Separate P and M plus orthogonal construct fixtures.
- ID-permutation and static-material-flux nulls.
- Conservative scheduled-run lock semantics.
- Baseline 001's original all-green claim is superseded by independent audits; repaired baseline 002 and hold-out 003 are complete.
- Exact-SHA numerical re-audit `NUM3` passed all 29 then-current tests, 1,024 force/one-step fixtures, and 167 subnormal radii.
- EXP02 per-run shards are written through temporary directories and atomic rename, pinned to a plan hash, verified by SHA-256/size on resume, and summarized without retaining all runs in memory.
- The streaming fixture proves byte-for-byte equality of all four raw tables against the full runner, rejects plan drift/corruption, and resumes without recomputation.
- Recovery fault injection includes a real child-process `os._exit(73)` after shard fsync and before atomic publication; restart quarantines the unpublished directory and converges to one verified result.
- Final derived files are atomically published, `manifest.json` is last, and `COMPLETE` requires all planned identities, hashes, sizes, actual CSV row counts, raw-index/summary consistency, and an exact reproduction command.

## ACTIVE EXPERIMENT

**NONE — Gray-Scott RETIRED (D-035, 2026-07-12). The decisive null fired.**

EXP-RD-04 (protocol SHA c08a2cc, frozen at f9da63d before any run; law 14 frozen; seeds 14001–14040 entirely unseen;
40/40 enrolled, 0 censored; sham==control 40/40): a **scrambled cargo** — identical total U mass, identical total V
mass, identical per-cohort mass, identical per-cell value multiset, identical destination, identical support
geometry, identical |DELTA|, with **only its internal organization destroyed** — re-establishes **19/40 = 47.5 %**
[32.9, 62.5] versus **17/40 = 42.5 %** [28.5, 57.8] for the intact entity. 16 units succeed under both. Paired exact
McNemar **p = 0.625**. Predeclared rule required S1 ∧ S2 ∧ S3; **S3 FAILED** → **candidate WITHDRAWN, Gray-Scott
RETIRED**.

What the causal protocol had been measuring was **delivery of sufficient V-rich material to a receptive site**, not
individuality. Continued cohort turnover, absence of old-site regeneration, observer robustness across 9 settings,
and a clean ambient null are **all satisfied by a scrambled lump**.

**S2 PASSED only as a pooling artefact**: NULL-NE and NULL-NE-M score 0/40 by construction (a non-entity region has
no V to regrow), so pooling them diluted the floor from 47.5 % to 15.8 % and let a dead candidate clear the 0.10
margin (Newcombe LB +0.108). Only the paired organization-destroying null caught it. **A null that cannot fire is
not a null.**

**BINDING (all future substrates): the scrambled-cargo null NULL-SC is a mandatory arm of every causal
intervention.** Every prior stage used a straw-man low-V PLACEBO (NULL-NE class) and therefore never tested a
positive against a cargo with the right matter and the wrong organization. **GATE-0** now precedes every law search:
a substrate is rejected unless intact cargo re-establishes where scrambled cargo does not. Gray-Scott would have
failed GATE-0 on day one.

**Superseded record (kept for audit):** EXP-RD-02 ran the frozen chain on the 9 frozen laws: hold-out 9/9 survive, but the causal intervention gives AUDITED 6/90 = 6.7% [3.1,13.8] with 83% destroyed, and 0/6 survive observer sensitivity -> NET 0 audited. Nothing promoted. Prior: EXP-RD-01 (D-030) gave 9 OPEN screening-permitted laws vs 0 in the exact CLOSED limit. NOTHING is promoted: the Flow-Lenia precedent (D-027) shows an identically-shaped screen died under replication. Tracer FROZEN (D-029); substrate QUALIFIED (D-028). The OPEN Gray-Scott substrate is QUALIFIED (D-028; 12/12, homogeneity null proves the forcing cannot impose a pattern; imposed-pattern control separated only by open-system rates). Closed Flow-Lenia retired (D-027). Prior: EXP-FL-03 WITHDREW the EXP-FL-02 positive (D-027): on 12 unseen seeds/law the audited rate collapsed to 2/46 (4.3%) and 0/2 survived cadence sensitivity; the dominant failure is frozen_lump (30/46) — structures re-establish but STOP turning over. Nothing is promoted. Prior: EXP-FL-02 (isolated mass-conservative reservoir-exchange throughput; exact OFF limit = current core) produced the project's first placebo-controlled, alias-audited causal survivors (D-026). NOT promoted: one causal seed per law. Prior: EXP-FL-01 map #2 (720 blind flux-favouring runs) was SCREEN NEGATIVE (D-025): 720/720 persistent structures (P~0.99), min mean-M=0.933, 0%% of runs with M<0.8, 0 permitted. Tracer resolution verified adequate (D-024; not a metric artefact). Assessment: the minimal fixed-law mass-conservative Flow-Lenia core LACKS a material-throughput mechanism. EXP_FL_00 qualified the stack (D-022); Particle Dynamics retired (D-021). Next (user decision): a mass-conservative single-law Flow-Lenia config WITH genuine material throughput (glider regeneration / open-flux), same falsifiable protocol; no metric relaxation. The full causal ladder is negative (D-017..D-020) AND the EXP-REF-01 measurement positive control PASSED (the frozen stack recognizes and separates a known persistent dissipative organization from static flux), so the negatives are substrate results, not measurement blindness. Kill-switch review: `docs/PARTICLE_DYNAMICS_KILL_SWITCH_REVIEW.md`. Next substrate proposal (Flow-Lenia candidate, not assumed): `docs/NEXT_SUBSTRATE_PROPOSAL.md`. Substrate NOT switched autonomously — awaiting user confirmation of the candidate.

## LAST COMPLETED EXPERIMENT

`EXP-RD-04-20260712-001`: matched-null false-positive floor + prospective law-14 replication → **CLEAN
FALSIFICATION** (D-035). Preceding: EXP-RD-03 (D-033/D-034) — observer robustness RESOLVED (4/6 audited in all 9
offline observer settings at fixed physics / fixed `t*`); nested-support sweep **INCONCLUSIVE** on the entity
boundary (larger supports also transport a chemically depleted U halo — confounded with opposite signs); law-14
rate restated against ENROLLED units as 4/14 = 28.6 % [11.7, 54.6] vs 1/112 = 0.9 % for all other laws pooled.
EXP-RD-02 observer eliminations WITHDRAWN as invalid (D-032). Earlier: `EXP-REF-01-COREV0-20260710-001`: measurement positive control. Frozen stack RECOGNIZED a known persistent dissipative organization under turnover (P=1.0, M->0.25, probe-positive) and SEPARATED it from static flux on frozen observables (|circ| 0.147 vs 0; vdisp 0.090 vs 0) -> PASS (D-021, retire Particle Dynamics). Preceding: EXP03-C NEGATIVE (D-020); EXP03-B NEGATIVE (D-019); EXP03-A NEGATIVE (D-018); CORE V0 CASE A (D-017).

## OBSERVED

- Native Codex heartbeat `Emergent Dynamics Lab Autonomous Research` is ACTIVE at an exact 30-minute recurrence.
- New private GitHub repository `Mythmaker28/emergent-dynamics-lab` exists and is the `origin` remote.
- Historical local branch and commit exist; isolated historical tests: 19/19 pass.
- Archived historical CSV: 7,079 rows, Pearson `0.675724`, 0 rows for `P>0.8,M<0.5`.
- Current implementation tests: 38/38 pass.
- Current independent baseline: 36 runs, 36,722 repeated measurement rows, descriptive Pearson `r(P,M)=0.733162`, P range `0.287298–0.999985`, M range `0–1`.
- The unchanged initial probe contains 384 rows. Candidate audit finds 115 rows on clean tracks with at least eight observations and 20 physical endpoint pairs probe-positive under at least two cadences.
- The frozen cross-cadence/multi-seed rule selects laws `{1,3,6,10}` for fresh-seed hold-out.
- Independent numerical audit: nominal force agreement passed 10,000 fixtures, but the old vector norm failed at `r≈1e-158`; half-box reach and non-finite specs were unconstrained.
- Independent tracker audit: direct P/M/ID separation passed, but sparse look-alike alias, false split/merge semantics, incomplete edge logs, and stale death timestamps failed the stronger lineage/audit gate.
- First re-audit found one residual subnormal ordering error in the scalar force path; the reference now normalizes direction before multiplying magnitude, with a smallest-positive-subnormal regression test.
- Local post-fix validation: 1,024 force/one-step fixtures pass exactly and all 167 radii from `1e-158` through the minimum positive subnormal pass with zero path disagreement. Independent final numerical re-audit is still required.
- Repaired code uses `hypot`, finite/domain guards, force/one-step validation, full association-edge records, correct current timestamps, measurement interval flags, expanded tracker/detector sensitivity, and an explicit sparse-alias null.
- Final independent numerical re-audit `NUM3`: PASS exact; 29 tests, 1,024 fixtures, and 167 subnormal radii all pass.
- Repaired baseline 002 preserves 36,722 measurements, descriptive `r(P,M)=0.733162`, and 384 raw probe rows; 230 rows lack logged ambiguity/split/merge inside their interval, but all 384 retain unresolved alias risk.
- Candidate-audit join bug found after hold-out 002: corroborating cadences were not always independently clean. Hold-out 002 is invalidated with no accepted disposition.
- Corrected baseline selection yields only law 3, supported by screening seeds 101 and 303.
- Corrected hold-out 003: 5 runs, 5,885 repeated measurement rows, 30 raw probe rows; only seed 909 satisfies the clean-long cross-cadence endpoint rule. Frozen gate fails 1/5 < 2/5.
- EXP02: 648,740 measurements, descriptive `r(P,M)=0.731581`, 10,302 unchanged-probe rows, 7,186 interval-complexity-unflagged rows, 2,400 whole-track clean-long rows, and 94 same-endpoint cross-cadence endpoints.
- Independent candidate audit finds exactly nine laws eligible in two of three screening seeds: `{0,12,35,52,73,94,209,225,298}`. None qualifies in all three; all retain sparse-alias/static-flux risk and none is promoted.
- Independent statistical QA verified all 3,600 raw CSV hashes/sizes/row counts and found 10,101/86,573 tracks (11.67%) censored at time 12.
- The parent `measurement_aggregates.csv` fragmented nominally equal float `tau` keys. Raw data are intact; D-013 requires a separate integer-step corrected aggregate and preserves the flawed parent file unchanged.
- Direct diagnostics cover 47 cadence rows / 22 endpoints for the nine eligible laws: P and M recompute exactly, no compatible unselected edge is hidden, and zero rows reject static occupancy/look-alike alias.
- HOLDOUT04 executed all 45 preregistered law/seed runs from clean SHA `d9d9a52`: 41,889 measurement rows, descriptive `r(P,M)=0.698846`, 502 unchanged-probe rows, 140 whole-track-clean long rows, and 10 same-endpoint cross-cadence endpoints.
- Under the unchanged `>=2/5` fresh-seed gate, law 0 qualifies in seeds `{3002,3004}` and law 52 in `{3001,3003}`. Laws `{12,35,73,94,209,225,298}` fail and are not replaced.
- Every HOLDOUT04 probe and survivor retains unresolved static-flux/sparse-look-alike alias risk. The hold-out count is not an event-probability estimate and is not scientific promotion.
- ALIAS-INTERVENTION (frozen protocol @baf1fca, harness @b00322d): rigid off-site displacement of the candidate constituents, matched CONTROL/SHAM/PERTURBED/PLACEBO from an identical pre-intervention state. Enrolled units law0=5/40, law52=9/40 (rest censored). sham==control bit-for-bit everywhere; no F4/F5. Genuine turnover-individuality 0/5 and 0/9; three law-52 units re-establish only as rigid cohesive clusters (M~1.0, no turnover). Occupancy/look-alike NOT rejected at majority; CORE V0 survivors closed (CASE A, D-017).

## INFERRED

- The historical code is useful as audited reference behavior but its per-run P calibration and incomplete provenance should not be copied.
- The current tracker removes the historical hard dependency on shared IDs, reducing a central false-negative risk.
- Probe occupancy rises from `0.68%` at cadence 10 to `2.37%` at cadence 60, so sparse-observer effects remain a serious alternative explanation.
- Fresh-seed recurrence narrows the diagnostic target to laws `{0,52}` but does not distinguish an organization that moves or recovers from a stationary occupancy alias.

## OPEN HYPOTHESES

- CORE V0 may still couple loss of material to loss of morphology.
- Sparse snapshots or tracker thresholds may erase rare fast-turnover lineages.
- Density preference and orbital interactions may shift the joint P/M distribution if CORE V0 remains negative.
- A preregistered intervention that displaces a detected organization relative to its former spatial site, compared with an exact sham, may reject stationary occupancy without using diagnostic IDs for association or physics.

## KNOWN MEASUREMENT RISKS

- Tracker selection and ambiguous crossings.
- Connected-component bridge artefacts.
- P feature scaling and feature dominance.
- Repeated track/tau rows are pseudoreplicates, not independent trials.
- Right-censoring at the finite observation horizon.
- Static material-flux false positives.
- EXP02 raw shards are intentionally local/ignored; committed indexes and checksums prove integrity of present files but are not a remote raw-data backup.
- Crash recovery is fail-closed for missing, mismatched, or corrupt completed shards. Directory metadata fsync is not portable on this Windows path, so post-crash re-verification remains the durability boundary.

## NEXT ACTION

USER DECISION. Open Gray-Scott reaches the continued-turnover regime and its screening signal recurs robustly (hold-out 9/9), but displacement DESTROYS the structures (83%): the organization is maintained by its LOCATION in the chemical field, not carried by its material. Before any further substrate work, fix the self-flagged method weakness: pre-declare an observer-sensitivity design that perturbs cadence/tracker WITHOUT moving the enrollment point (t* must be held fixed across observer settings), and re-run it on any future audited unit. Options then: (a) accept that classical RD dissipative structures are site-maintained and are the wrong substrate for constituent-carried individuality; (b) test a substrate where structures are self-propelled/motile (so location is not the carrier); (c) revisit whether 'constituent-carried under displacement' is the right operationalisation of individuality at all. Do NOT relax thresholds, add composites, or select laws visually.


## MODEL NOTE (2026-07-10)

The Fable 5 model lock was **explicitly lifted by the user** on 2026-07-10. EXP03-A was designed, validated,
preregistered, and screened under `claude-opus-4-8` with the user's authorization. Earlier CORE V0 / alias-
intervention artefacts are deterministic and independently reproducible regardless of orchestrating model.

## DO NOT RESURRECT

- Historical Hopfield/CA claims or legacy memory scores.
- `theseus_score`, composite `memory_score`, or post-hoc threshold relaxation.
- Mutation, neighbor contagion/type transition, or particle recycling before the causal ladder authorizes them.
- Claims that the historical 7,079-row experiment was independently reproduced.


---

# HEAD (2026-07-14) — the repaired discovery architecture is RETIRED; EXP-SC-01 stays BLOCKED

**D-064.** The single authorized repair of D-063 was built and qualified on development: **EXP-GT-MODULES, 18/18**.
A gate is no longer a *position* but a **maximal connected cluster of computing cells, bounded by conductors**,
whose boundary, parents, outputs, truth table, delays and quotient are all **inferred by intervention**. Five of my
own defects had to be removed to get there: an ablation cannot isolate a direct edge (a **one-step pulse** can); a
structural edge can be **dynamically masked** by saturation (contexts, unioned); a **constant-zero cell can still
be a causal parent**; a vacuous copy test read **absence of evidence as evidence of absence**; and the boundary is
**not a growth rule** (growth shatters on a reconvergent diamond, with the winner decided by iteration order).

**D-065.** The frozen observer was then run **exactly once** on a fresh split holding out topology, layout, phase,
program, module implementation and intervention schedule, including two gate implementations never used or
inspected during the repair. **It FAILED.**

*What was fixed, and it is real:* on unseen implementations — gate recall **100 %** (was 0.00), boundary **exact**
(IoU 1.000), parents, outputs, internal delay and cell count all **100 %**.

*What failed:* function accuracy **50 %** on unseen implementations, conditional edges 58 %, and **false certainty
6/24** against a bar of zero written into the harness before the run. Cause: `xnor_and`'s module boundary includes a
**re-timing buffer carrying a delayed copy of another parent**; the detector clamped it as an independent input,
measured the function **off the manifold the machine can realize**, and confidently emitted a three-input table.
Consequently it **cannot recognize an unseen implementation of AND as the same macro object as the AND it knows** —
the entire purpose of the repair.

Same error as D-053 and D-063: **a representational boundary mistaken for a causal one.**

**Per the preregistered rule: RETIRED. No second repair cycle.** Nothing is patched or re-tuned. The eight
prospective worlds are **BURNED** (`DIAGNOSTIC_ONLY`).

## What a conceptually different discovery observer must do

1. A module's interface is its **independent causal sources**, not its conductor-bounded frontier: trace every
   boundary parent back through conductors to the cell that originates it, and deduplicate parents that share one.
2. Measure the truth table on the **reachable manifold** of parent assignments. Off-manifold rows are
   counterfactually meaningful but are **not the module's function**, and must never enter a quotient.
3. **Test** independence between parents; never infer it from their being distinct cells.
4. Where the manifold cannot be established, the answer is **INDETERMINATE** — not a confident table.

**EXP-SC-01 remains BLOCKED** and will stay blocked until the *complete minimal hierarchy* — not merely gate
detection — qualifies prospectively.

## Isolated branch update — EDL-ASTRA-FLAGSHIP-AUDIT-01, 2026-09-05
This branch records an existing-data audit, not a new experimental route. FDFLT01 53/192 and persistence candidate B core results independently verified; OMLDCT03 outside frozen accrual and inconclusive. FLAGSHIP_NOT_YET_JUSTIFIED. CCRA01/Sept-4 findings await exact bundle. No new worlds authorized. See audit/edl-flagship-01/ASTRA_INDEPENDENT_AUDIT_FR.md. Earlier state text is historical, not a renewed execution instruction.


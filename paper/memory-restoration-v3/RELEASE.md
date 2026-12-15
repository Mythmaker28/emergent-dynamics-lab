# Version 3.0 · author review candidate

**Tommy Lepesteur**, Independent Researcher, Rennes, France. ORCID [0009-0009-0577-9563](https://orcid.org/0009-0009-0577-9563). Prepared 15 December 2026. No publication or DOI registration performed.

## Suggested Zenodo metadata

**Title**
Causal Persistence Through Material Turnover Without Evidence of Local Ownership: A Prospective Test of Engineered Memory in Simulated Droplets

**Version** 3.0 · **Resource** Preprint · **Language** English

**Previous version** [Version 2](https://doi.org/10.5281/zenodo.21948773) · [Concept record](https://doi.org/10.5281/zenodo.21403457)

Machine-readable candidate metadata are in `ZENODO_METADATA.json`. The record
is not authorized for upload from this branch. `LICENSE_OR_LICENSE_MAP.md`
identifies an unresolved reuse licence for bundled repository code; resolve it
before deposit.

**Description**

An engineered memory can remain predictive and causally active through material turnover. In the historical prospective experiment, 21 of 50 simulated worlds met the validity criteria. The local representation did not establish the specified exclusive advantage over competing summaries. That question remains open.

Version 3 adds a separate exploratory experiment on rewriting after global memory erasure. In two previously examined and four new worlds, we imposed opposite equal-dose spatial sequences. We erased the two memory fields, matched nutrient and attractant maps once between histories, and allowed the model to evolve. Among the four new worlds the signed spatial contrast at step 16 was 0.013–0.050% of the erasure-only comparator. The contrast was negative at step two and positive at step sixteen, contrary to our endpoint prediction. A constructed comparison retaining density differences with matched internal concentrations nearly reproduced the small response. Without matching the physical fields, the fast contrast returned at roughly 40–43% of its initial value, while the slow contrast reversed sign. In a frozen follow-up, the intact contrast agreed with the sum of an unrefreshed trace and fresh writing in eight of eight dependent comparisons, with normalized interaction below 0.14%. Earlier inputs still affected the response after 28 identical final input steps. A post hoc two-rate fading model predicted the sign of 24 held-out schedule contrasts but met its frozen 1% accuracy target in only 14. These results support a route from residual physical structure to fresh writing under the specified rules while rejecting the fitted two-rate summary at the specified precision. Autonomous repair, exclusive ownership and generalization to new worlds remain open.

**Keywords** artificial life, causal inference, material turnover, reaction–transport systems, simulated memory, paired interventions, reproducibility

## Changes and provenance

- Preserve the historical outcome and analysis population. Section 7, Figures 6 and 7 and Table 2 are new. The abstract, scope, limitations, conclusion and disclosures distinguish the new measurements from the earlier work. The original paper's supplement and numerical reconciliation files remain available from the Version 2 record. Historical simulation campaigns were not run again.
- The deposited Version 2 package was downloaded from Zenodo record `21948773`. Its tar MD5 is `8a547eb521cfa470590eaf484523bf75`, matching the value displayed by Zenodo. All internal `SHA256SUMS` entries passed. The deposited manuscript source SHA-256 is `1ef9e8be51eac3908ad2025bafa7cda466441c443c3d5ddb2c52f487cc5ff148`. A machine-readable continuity audit checks ten claim-boundary passages, six numerical groups and two known wording regressions against that exact source. This replaced the earlier comparison to an August working antecedent. The separate September PR35 manuscript remains the code-provenance reference for C1c.
- MR03 uses the source, frozen manifest, and observations at Git commits `88c8fb1d01b12a78469d7f2cd70cdd8062b0d5e6`, `df20ebc2e0e5b68a6f5c28fb1d6f99ab429b832d` and `03e0eb7db7a75f0d5babb07d9ddfb2d9d1be5abd`. All paired world outcomes, including the failed prediction, are included.
- MR04 follows a suggestion by Claude after inspecting MR01. Against four previously seen MR03 backgrounds we froze the comparison of previously unseen intact paths at `7bce226779563e25920aeea4121a81f451ec62a9` after implementing `1e2de0d783a2192c04b1f2b368074a0d632693c4`. Observations are at `d9bbd7ac05e247b1420d5a3158a5cf3d776fc3dd`. The two channels per world are dependent.
- MR05 compares early and late inputs on six reused backgrounds. Code `8efe61da`, freeze `85c06465`, observations `46d0f309`. Across 24 new histories the early effect survived a common 28-step ending. A geometric approximation missed its 1% criterion. The two-rate counterexample was constructed afterwards.
- MR06 tests that two-rate construction without refitting on the same six backgrounds. Code `475b3510`, freeze `45cc6f3c`, observations `a300402b`. All 24 held-out contrasts had the predicted positive sign, but only 14 met the frozen 1% relative-error limit. All 12 earlier-comparison signed errors were positive (+0.6307% to +2.3860%), and 9 of 10 accuracy failures occurred in worlds 104--106; these are descriptive patterns, not causal explanations. Complete failures and controls are retained.
- Historical text and figures are attributed to Tommy Lepesteur under CC BY 4.0 as in the earlier release. The exact deposited V2 TeX and its deposited licence map are included under `provenance/v2-deposited/` for continuity audit only. No root repository licence exists at this checkpoint, so the reuse terms for bundled later code remain unresolved rather than being described as “applicable repository terms.” Resolve that point before deposit. Use the **New version** action from Version 2 record `10.5281/zenodo.21948773`; do not assign the V1 DOI, concept DOI or any invented DOI to the new files.

## Reproduce the new experiment from the extracted package

Use CPython 3.12.16 on Linux x86-64, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and pytest 8.4.2. Run from the package root in an environment without debugger tracing. No full simulator checkout is needed. The manifest pins the numerical environment and code hashes. A full history of the repository and older intermediate archives are outside the package.

```bash
sha256sum -c SHA256SUMS
python -m pytest -q research/mr00 research/mr01 research/test_write_sources_mr01.py research/mr02 research/mr03 research/test_verify_mr03_patterns.py research/test_portable_mr03.py research/mr04 research/test_verify_mr04.py research/test_report_mr04.py research/mr05 research/test_verify_mr05.py research/test_report_mr05.py research/mr06 research/test_verify_mr06.py research/test_report_mr06.py research/test_audit_v2_v3.py research/test_audit_v3_claims.py research/test_audit_v3_release.py research/test_audit_v3_archive.py
python -m research.audit_v3_claims
python -m research.audit_v3_release
# Run from outside the extracted ZIP against the downloaded archive:
python -m research.audit_v3_archive /path/to/Lepesteur_Causal_Persistence_V3_Source_Data.zip
python -I -S research/verify_mr03_patterns.py
python -m research.portable_mr03 replay mr02
python -m research.portable_mr03 replay mr03
python -m research.report_mr03
python -I -S research/verify_mr04.py
python -m research.mr04.interaction replay
python -m research.report_mr04
python -I -S research/verify_mr05.py
python -m research.report_mr05
python -m research.mr05.order replay
python -I -S research/verify_mr06.py
python -m research.report_mr06
python -m research.mr06.holdout replay
python -m research.audit_v2_v3 --v3 paper/memory-restoration-v3/manuscript/main.tex
cd paper/memory-restoration-v3/manuscript
python table.py
pdflatex -no-shell-escape -halt-on-error main.tex
bibtex main
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
```

The portable verification tools added at Git commit `556d8ade` are separate from the frozen modules. For an ordinary Git checkout, first use `python -I -S research/portable_mr03.py prepare /tmp/edl-review` and run the tests and replays in that new directory. Its 128 pinned MR00–03 inputs include 37 simulator files and 32 compressed files with both archive and decompressed hashes. Preparation accepts only exact bytes or a uniform CRLF conversion to the exact expected bytes. For MR04–MR06 preparation also checks their separately frozen manifests and code and stages their data. Replay is strict and requires the exact recorded environment. The standalone ZIP already contains the expected bytes. The PDF build requires the original source folder or the ZIP, as the test copy contains only the verification subset.

The portable checks regenerate each trajectory in MR02 and MR03. All measured concentrations, activation conditions, operations, state and ledger digests must match exactly. Only the three direct writing diagnostics N, attractant and mean uptake in writing-on comparisons allow the frozen error bound of 1e-12 + 1e-10 times the absolute reference. Recompression is reported separately. An explicit `--allow-python-patch` flag permits a different 3.12 patch level in the portable checks and records the real version. This leaves the original pilot guards intact. CPU features and zlib version accompany the output. The strict replay in the original environment remains available as `python -m research.mr03.audit results/memory-restoration-03/paired-01`.

The independent decimal check uses the raw nine-site patterns for 408 CSV rows and 72 printed contrasts. The lower endpoint at step two rounds to −0.01557 millionths in this revision. The tests include altered fields, missing operations, changes in compression and corrupted checksums.

The MR04 reader independently recomputes eight endpoints. Its report checks all 136 rows and rebuilds Figure 7. MR05 and MR06 have independent decimal readers and exact transition replays. The last commands regenerate Figure 6, Table 2 and the paper with a full local TeX Live installation. PDF binary equality across TeX installations is not expected. MR00–MR02 reports include commands to rebuild older archives separately.

The candidate PDF in this package was compiled with Tectonic and retains all
text and vector content after Ghostscript 10.05.1 `/ebook` optimization of
embedded raster images. That delivery optimization is not a scientific
transformation; a freshly compiled PDF may therefore be larger and
binary-different while the source, figures and audited claims remain identical.

`V2_TO_V3_AUDIT.json` records the successful continuity check against the exact deposited V2 source, now included byte-for-byte in `provenance/v2-deposited/` with its source record and deposited licence map. The audit restored the exact selection-independence qualification, the conditional nature of the operator-to-availability mapping, the sufficiency wording, the environmental-trail precedent and its reference. It does not assert that every V2 sentence is unchanged. The V3 abstract, new section, scope, limitations, conclusion, availability and disclosure text are intentionally edited. The official V2 record remains the authority for Version 2; the included copy is only an audit input.

`CLAIM_AUDIT.json` is a second, narrower release gate for the new material. Its standalone standard-library reader imports none of `research.mr0*`, derives 29 printed values, signed-error patterns and pass counts from the committed CSV files, requires their rounded manuscript anchors, and validates every included PNG header, dimensions and SHA-256 digest. Adversarial tests remove a manuscript value and a signed-error statement and must make the audit fail.

`RELEASE_AUDIT.json` is the fail-closed metadata and provenance gate. It permits only the deposited V2 DOI, V1 DOI and concept DOI, rejects an invented V3 DOI or premature authorization, checks the exact deposited V2 source and licence-map bytes, and requires the code-licence blocker to remain visible. `PASS_WITH_DECLARED_BLOCKERS` means integrity passed; it does **not** mean the candidate is ready to deposit.

`research.audit_v3_archive` checks the final ZIP as an object: unique sorted members, safe relative paths, fixed timestamps, no caches or build debris, exhaustive hashes, exact V2 provenance, the stable manuscript filename and a 250 MB upper bound. Its tests also build the package twice and require byte-identical ZIPs, then prove that traversal paths and a corrupt manifest are rejected.

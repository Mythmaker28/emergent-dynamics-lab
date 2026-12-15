# Licence map — Version 3 author-review candidate

This file records what can and cannot presently be asserted. It does not
publish, merge or relicense repository material.

| Component | Status for the candidate |
|---|---|
| Version 3 manuscript and rendered figures | CC BY 4.0, as stated in `manuscript/main.tex` |
| Historical Version 2 source copied under `provenance/v2-deposited/` | CC BY 4.0 under the exact deposited licence map included beside it |
| Bibliographic records | Reproduced for citation; cited works retain their publishers' terms |
| MR result tables, manifests and reports | Author-generated research material; no separate machine-readable licence file was found in the repository tree |
| Python and simulator source included for reproduction | **Reuse licence unresolved:** no root `LICENSE`, `COPYING` or `CITATION.cff` exists at PR43 checkpoint `04ce25e3` |
| `SHA256SUMS` | Generated factual integrity metadata |

The public V2 package licensed its own scripts under Apache-2.0, but that does
not by itself license later or separately sourced repository code. The V3 ZIP
may be used by the author for private review. Before public Zenodo deposit,
Tommy should either add an explicit repository/code licence that covers the
bundled sources, or publish a package whose reuse terms are stated component
by component. The Zenodo record-level CC BY 4.0 label must not be presented as
silently relicensing code whose terms have not been established.

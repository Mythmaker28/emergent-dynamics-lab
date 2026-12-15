# MR03-REF · provenance review for version 3

Interactive reviewer, 15 December 2026 02:05–02:08 Europe/Paris. Start and end
on the targeted mirror of PR43 at 860c8cf017e8a599c3127c675214342e6c5ab450.
Only this journal added by the reviewer, pending integration. No simulator
run, remote write or publication. Read AGENTS, charter, scoped state and
decisions, indexes, latest MR02 journal, manifest and summary, PR21 metadata,
PR35 manuscript and provenance, and research/mr00/source.py.

**HYPOTHESIS.** The exact public baseline for the requested V3 can be identified,
and the source subset used by the new simulations can be verified independently.
**WHAT WOULD FALSIFY THIS?** A mismatch in version metadata, a missing simulation
dependency or a file hash inconsistent with the capsule manifest.

**OBSERVED.** General web search did not return the full reference. The live
[Zenodo record](https://zenodo.org/records/21948773) identifies Tommy Lepesteur,
ORCID 0009-0009-0577-9563, *Causal Persistence Through Material Turnover Without
Evidence of Local Ownership: A Prospective Test of Engineered Memory in Simulated
Droplets*, v2, 15 August 2026, preprint, CC BY 4.0, DOI 10.5281/zenodo.21948773.
These MD5 values are transcribed from the Zenodo file list. This reviewer did
not download or independently hash the deposits.

| V2 file | Zenodo MD5 |
|---|---|
| persistence-without-ownership-v2-package.tar_1.gz | 8a547eb521cfa470590eaf484523bf75 |
| PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2_1.pdf | cfdd86c176f823acf07265c8922a550e |
| PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2_SUPPLEMENT_1.pdf | b2691fde464031e81fe0eaf34b0cb5d7 |

The V2 record gives 21 valid worlds out of 50 (54001–54050), a 0.1648
absolute uptake decrement and an unmet local exclusivity criterion. PR35's
5 September *Testing causal memory expression and local predictive advantage
after material turnover* is a later author-review reconstruction. Its 5.57%
value averages target-level fractional reductions within and across worlds.
Keep these distinct from the MR paired contrast and its concurrent denominator.

**Verification.** From repository root, compare the pinned input manifest and
its source entries using the following static check. All 37 sources used by
the MR binding are available here. All 43 source files present in this targeted
mirror match the manifest, which lists 72 in the complete historical capsule.

```bash
python - <<'PY'
from pathlib import Path
import hashlib, json
p = Path("paper/causal-persistence-ownership-01")
m = (p / "INPUT_MANIFEST.json").read_bytes()
assert hashlib.sha256(m).hexdigest() == "6b68184185d6225a1cfbae7d175fcf06609e17d0d81ebd38b4af8475513a2884"
for f in json.loads(m)["files"]:
    if not f["path"].startswith("source_model/"):
        continue
    x = p / f["path"]
    if f["source_path"].startswith("edlab/") or f["source_path"] == "experiments/individuation/causal_confirm.py":
        assert x.is_file()
    if x.is_file():
        assert f["source_commit"] == "06fd9524f5c7ffb329ee850a10bd9959f2f0bde5"
        assert hashlib.sha256(x.read_bytes()).hexdigest() == f["sha256"]
PY
```

**INFERRED and handoff.** Keep the requested V3 attached to the August preprint.
Identify the new exploratory simulations separately from the prior sealed family.
Preserve the paths and byte encodings above, all frozen MR test files and prior
MR inputs. Verify the V3 package from a clean extraction. The V2 DOI only
identifies the previous publication. A V3 DOI has not been assigned here.

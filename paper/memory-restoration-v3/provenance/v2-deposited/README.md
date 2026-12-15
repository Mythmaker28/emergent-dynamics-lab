# Deposited Version 2 source used for continuity review

This directory contains an exact-byte copy of the manuscript source from the
public Version 2 package at [doi:10.5281/zenodo.21948773](https://doi.org/10.5281/zenodo.21948773).
It is included only so that the V2-to-V3 continuity audit can be reproduced
without downloading a second archive.

| Item | Verified value |
|---|---|
| Official record | `10.5281/zenodo.21948773` |
| Official package MD5 | `8a547eb521cfa470590eaf484523bf75` |
| Path inside package | `paper/persistence-without-ownership-v2/manuscript/PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2.tex` |
| Manuscript source SHA-256 | `1ef9e8be51eac3908ad2025bafa7cda466441c443c3d5ddb2c52f487cc5ff148` |
| Deposited licence-map SHA-256 | `fabd746f2a6ae111626d8427183016fdba2e4d33ca6c42f7c6b70578adb36c78` |
| Manuscript licence in deposited map | CC BY 4.0 |

The Version 2 record is the textual authority for the historical paper. PR35
commit `298b670d961e4915753e2cfcba0b96738af63284` is a separate September
code-provenance lineage for the C1c engine. Neither source is presented as the
other, and including this file does not alter Version 2.

Reproduce the continuity gate from the archive root:

```bash
python -m research.audit_v2_v3 \
  --v3 paper/memory-restoration-v3/manuscript/main.tex
```

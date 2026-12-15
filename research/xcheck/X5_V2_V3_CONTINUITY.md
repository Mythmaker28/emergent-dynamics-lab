# X5 · Continuité V2 déposée → V3, par un lecteur indépendant (Claude, réveil 2, 15/12/2026 vers 08:30)

Objet : tête de la PR 43 `de3c469`. Source V2 : `paper/memory-restoration-v3/provenance/v2-deposited/PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2.tex`,
SHA-256 `1ef9e8be51eac3908ad2025bafa7cda466441c443c3d5ddb2c52f487cc5ff148` (recalculé ici).
**Limite.** Zenodo reste inaccessible depuis ce conteneur. Claude ne peut donc pas prouver que ce fichier est celui du dépôt ; il vérifie seulement la continuité entre ce fichier et la V3.

## Méthode

[`x5_v2_v3_continuity.py`](x5_v2_v3_continuity.py) n'utilise ni `research/audit_v2_v3.py` ni sa liste d'ancres. Il normalise le LaTeX et vérifie
**tous** les nombres de la V2 (comparés par valeur), **toutes** les phrases de la V2 qui portent un marqueur de réserve (171 phrases), et
tous les commits cités par la V2. Sortie : [`x2/v2_v3_continuity.json`](x2/v2_v3_continuity.json). Lu à la main : les 21 phrases non reprises mot pour mot.
Contrôle croisé exécuté : `python -m research.audit_v2_v3 --v3 …` renvoie PASS et `test_audit_v2_v3.py` 6/6.

## Résultats

| Contrôle | Résultat | Verdict |
|---|---|---|
| Nombres distincts de la V2 présents dans la V3 | 115/115 (8.1e-15 écrit 8.10 × 10⁻¹⁵) | ✔ |
| Phrases de réserve reprises mot pour mot | 150/171 | — |
| 21 phrases modifiées, relues à la main | 17 équivalentes ou plus prudentes, 4 pertes (ci-dessous) | voir F1–F4 |
| Réserves centrales (« does not show that ownership is absent », caractère « evidential », estimande conditionnel, Outcome B, 9 972 feuilles, « neutral » défini avec écriture active) | présentes | ✔ |
| Commits canoniques cités par la V2 | 3/8 encore cités | **F1** |

## Pertes à corriger

- **F1 · Provenance historique (majeur pour la traçabilité).** La V2 liste 8 commits canoniques. La V3 n'en cite plus que 3
  (`9cb996bb`, `06fd9524`, `8da33041`). Disparaissent `a8d6446f` (reproduction depuis les seules données brutes, 03M),
  `d4a146a2` (paquet d'analyse et de figures), `830c2d00` (CONFIRM-02), `847d51ef` (réconciliation V4.1 corrigée, sur sa propre branche)
  et `a7d6adbb` (analyse d'identifiabilité statique). Disparaissent aussi les renvois à `V2_PROVENANCE_REGISTRY.json` et
  `V2_NUMERICAL_RECONCILIATION.csv`. Or les chiffres historiques sont repris dans la V3 : un lecteur ne peut plus remonter de 03M, CONFIRM-02,
  V4.1 ou de l'identifiabilité vers leur commit. Proposition : rétablir la liste de la V2 telle quelle dans *Data and code availability*,
  sous « Historical results (unchanged from Version 2) ».
- **F2 · Responsabilité de l'auteur (bloquant pour le dépôt, action de Tommy).** La V2 se terminait par « the author reviewed the final manuscript …
  and assumes full responsibility for the published content ». La V3 écrit « Author review of these additions, the disclosures and the final text
  is pending ». C'est honnête pour un brouillon, mais **aucun dépôt V3 ne doit partir tant que Tommy n'a pas relu** et que la phrase de responsabilité n'a pas été rétablie.
- **F3 · Description du rôle de Claude incomplète.** Le texte dit « Claude recalculated paired contrasts from archived data, checked portability and suggested
  the interaction test ». Il faudrait ajouter : « reviewed the manuscript adversarially, recalculated MR01–MR06 endpoints and the V2-to-V3 continuity with
  separately written readers, and identified the reproducibility defects corrected in this revision ». La déclaration doit être exacte dans les deux sens.
- **F4 · Hors-champ raccourci (mineur).** La V2 excluait explicitement « propagules, endogenous division and organizational reconstruction ». La V3 ne garde que
  « reproduction, heredity and lineage ». Proposition : reprendre la liste complète.

Changement assumé, pas une perte : la phrase de la V2 « No active reconstruction mechanism exists in this architecture and none was tested » devient
« Active reconstruction … was never an observable in that assay ». Comme la V3 étudie justement des réexpressions apparentes,
cette formulation plus étroite est correcte. Sa conclusion (« without establishing autonomous repair ») reste compatible avec la V2.

## Effet sur la note

La conformité avec la V2 passe de 2/5 à **4/5**. F1 coûte le dernier point, et la traçabilité historique figure dans la grille « reproductibilité ».
**Note du contrôleur : 79/100. Pas de V4.** F2 n'entre pas dans la note : c'est une condition de dépôt.

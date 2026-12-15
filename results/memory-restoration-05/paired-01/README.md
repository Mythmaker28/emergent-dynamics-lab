# MR05 · Même fin, début différent

**Question.** Après effacement des deux mémoires, la réponse change-t-elle quand on échange les deux premiers blocs d’apports en gardant les 28 derniers pas identiques ? Une décroissance géométrique unique reproduit-elle le contraste de l’ancien calendrier à 1 % près ?

[Code](https://github.com/Mythmaker28/emergent-dynamics-lab/commit/8efe61da3555c09d58ed6409f0cb6302c9741e18) · [Gel](https://github.com/Mythmaker28/emergent-dynamics-lab/commit/85c0646567cc475338931ef8c4a8eddb01682856) · [Annonce avant exécution](https://github.com/Mythmaker28/emergent-dynamics-lab/pull/43#issuecomment-7720606244) · [Inventaire](inventory.json) · [Durée](timing.json)

## Protocole et résultats

Six mondes de MR03 déjà vus, quatre nouveaux calendriers chacun, aucune sélection. Au pas 800, zone fixe 3 × 3. Chaque lettre représente huit pas d’apport de 0,03 par site dans la colonne gauche L ou droite R. Puis quatre pas bilatéraux de 0,015 et huit pas libres. Chaque site stimulé reçoit 0,54 au total. Au pas 844, on conserve ou efface globalement les deux mémoires sans modifier les champs physiques. Écriture active et coupée, sham, 16 pas libres. La réponse primaire est le contraste droite moins gauche de la mémoire réécrite à +16.

Les quatre réponses sont a = LRLR, b = LRRL, c = RLLR, d = RLRL. E1 = a−c et E2 = b−d sont les effets du début pour chaque fin. E est leur moyenne. L = (a−b+c−d)/2 mesure l’effet moyen des deux blocs tardifs. J = E1−E2. Le contraste B entre LLRR et RRLL était connu dans MR03. En millionièmes de concentration, les valeurs à +16 sont les suivantes.

| Canal | E | L | E/L par monde | Erreur relative sur B |
|---|---:|---:|---:|---:|
| Rapide | 97,86–100,94 | 316,58–327,78 | 30,79–30,91 % | +2,411–2,420 % |
| Lent | 131,32–135,41 | 432,36–447,55 | 30,25–30,37 % | +2,466–2,475 % |

- **Prédiction sur le début vérifiée** dans les 12 comparaisons dépendantes des 6 mondes. E1 et E2 dépassent 10⁻¹² et E < L. Se souvenir seulement du dernier côté stimulé ne suffit pas. Le rapport E/L compare deux interventions. Il ne chiffre pas la fraction d’information préservée.
- **Approximation à un seul rythme en échec** dans les 12 cas. Pour des poids proportionnels à (r³, r², r, 1), E/L = r² et B/L = (1+r)². La prédiction surestime B au-delà du seuil de 1 %. Ce contrôle utilise une référence connue.
- **Contre-exemple après observation.** Deux réponses géométriques contribuant chacune à la moitié de L peuvent reproduire E,L,B par construction. Pour v = E/L et u = (B/L−1−v)/2, les deux facteurs sont u ± √(v−u²). Le calcul direct donne 0,345–0,352 et 0,697–0,703 par bloc environ. Il impose cependant J = 0 alors que |J| vaut 0,0145–0,1072 millionième. Ces paramètres ajustés ne prouvent ni deux réservoirs physiques ni reconnaissance abstraite de l’ordre. À vérifier sur une séquence non utilisée pour l’ajustement.

## Reproduction

[Instructions de préparation pour un clone Git](../../../paper/memory-restoration-v3/RELEASE.md). Les six CSV conservent 816 lignes, concentrations en unités du modèle, ratios en fractions, canaux 0 rapide et 1 lent. Les six JSON compressés donnent les motifs, densités, contributions et empreintes indexés par histoire, mode, pas et bras. Les verdicts concernent exclusivement le bras global avec écriture à +16. Aucun site perdu ni incident. Durée 40,14 s, 857 640 octets avant le journal de durée. Rejeu strict en 40,28 s sur 1 536 transitions hors sham et 768 shams. Bilan de concentration, résidu maximal 1,67 × 10⁻¹⁶ au plus.

```bash
python -m pytest -q research/mr05 research/test_verify_mr05.py research/test_report_mr05.py
python -I -S research/verify_mr05.py
python -m research.report_mr05
python -m research.mr05.order replay
```

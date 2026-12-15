# MR04 · Quand le signal intact masque deux traces opposées

À +16, le contraste de mémoire intact s’approche-t-il de la somme de la trace sans écriture et du contraste réécrit après effacement global ?

[Code](https://github.com/Mythmaker28/emergent-dynamics-lab/commit/1e2de0d783a2192c04b1f2b368074a0d632693c4) · [Gel avant calcul](https://github.com/Mythmaker28/emergent-dynamics-lab/commit/7bce226779563e25920aeea4121a81f451ec62a9) · [Annonce](https://github.com/Mythmaker28/emergent-dynamics-lab/pull/43#issuecomment-7720291640) · [Données](https://github.com/Mythmaker28/emergent-dynamics-lab/commit/d9bbd7ac05e247b1420d5a3158a5cf3d776fc3dd) · [Inventaire](inventory.json)

## Portée

Claude a formulé cette hypothèse après examen des mondes 101–102 de MR01. Le test porte sur les quatre autres mondes de MR03. Leurs trajectoires avec effacement étaient connues. Seules les trajectoires intactes à écriture active et coupée sont nouvelles. Aucune nouvelle graine, aucun regroupement avec les 21 mondes de l’étude de renouvellement.

Chaque départ au pas 800 conserve les neuf sites de MR03. Histoires LR et RL de même dose, intervention au pas 844 après huit pas libres. On laisse les nutriments et l’attractant tels quels. Pour chaque canal, D est le contraste droite moins gauche de LR moins celui de RL. On note A le D intact, T le D intact sans écriture, W le D réécrit après effacement global et Z le D effacé sans écriture. Interaction I = A − T − W + Z. Seuil fixé pour les huit comparaisons à +16, q = |I| / min(|T|, |W|) ≤ 1 %. Le dénominateur est la plus petite amplitude des deux composantes. La perte d’un site ou un dénominateur ≤ 10⁻¹² empêche de valider le critère.

![Les deux canaux selon le temps](rewrite.png)

## Observé

A, T, W et I sont en millionièmes de concentration. Z est exactement nul partout. La dernière colonne compare W au contraste **avant** effacement. Les deux canaux d’un monde sont dépendants.

| Monde | Canal | A | T | W | I | q (%) | W / avant (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| [103](73125103.csv) | rapide | 1701,37 | 928,38 | 773,62 | −0,631 | 0,0815 | 42,68 |
| 103 | lent | 19,27 | −1029,03 | 1049,11 | −0,810 | 0,0787 | −106,26 |
| [104](73125104.csv) | rapide | 1713,39 | 952,29 | 761,78 | −0,679 | 0,0891 | 40,90 |
| 104 | lent | 175,65 | −856,84 | 1033,35 | −0,864 | 0,1008 | −127,43 |
| [105](73125105.csv) | rapide | 1704,29 | 948,66 | 756,42 | −0,793 | 0,1049 | 40,67 |
| 105 | lent | 204,38 | −820,64 | 1026,02 | −1,001 | 0,1220 | −133,48 |
| [106](73125106.csv) | rapide | 1692,92 | 945,35 | 748,42 | −0,849 | 0,1134 | 40,28 |
| 106 | lent | 250,24 | −763,88 | 1015,20 | −1,068 | 0,1399 | −142,70 |

Les 8/8 comparaisons passent sur les 4/4 mondes. Le rapport spatial secondaire remplace D par le vecteur LR−RL des neuf cases et les valeurs absolues par des moyennes quadratiques. Il va de 0,0782 à 0,1405 % à +16. Aucun seuil ne lui a été appliqué. Le plus grand q passe de 0,000163 % à +1 à 0,0555 % à +8, puis 0,1399 % à +16. Les CSV gardent les 136 lignes, y compris les dénominateurs nuls à l’origine et toutes les valeurs intermédiaires. Canal 0 rapide, 1 lent. Dans les CSV, les concentrations sont en unités du modèle et les rapports en fractions.

La trace négative et la nouvelle écriture positive se compensent presque dans le canal lent du monde 103. La faible interaction porte sur cette lecture et cet horizon. Les rétroactions via l’absorption et l’attractant peuvent se compenser. Un contraste réécrit de signe opposé ne démontre ni restauration autonome ni récupération du motif entier. Le forçage confond ordre et récence. La fenêtre est fixe.

## Contrôles effectués

- Les quatre checkpoints et huit séries effacées sont liés par empreinte au [manifeste](../../../research/mr04/manifest.json). Chaque état effacé rejoint la trajectoire de MR03, champs et bilans inclus. Aucune perte de support, aucun remplacement.
- Collecte sans altération de l’état natif, sham identique à l’intact, 512 transitions hors sham et 256 shams rejoués. Résidu absolu maximal de concentration 1,67 × 10⁻¹⁶ et de quantité extensive 8,33 × 10⁻¹⁷, bornes arrondies vers le haut. Les motifs, densités, termes et empreintes d’état sont dans les quatre JSON compressés, indexés par régime, histoire, pas, intervention.
- Calcul en 12,72 s, 276 408 octets avant le journal de durée. Plafonds 180 s et 250 Mo. Rejeu en 13,37 s. Le second lecteur recalcule les huit résultats avec 48 chiffres décimaux depuis les neuf cases.
- Le lecteur peut être exécuté directement dans le dépôt. Pour les autres commandes depuis un clone Git, suivre la préparation du [guide](../../../paper/memory-restoration-v3/RELEASE.md). Le rejeu strict demande l’environnement du manifeste.

```bash
python -I -S research/verify_mr04.py
python -m pytest -q research/mr04 research/test_verify_mr04.py research/test_report_mr04.py
python -m research.mr04.interaction replay
python -m research.report_mr04
```

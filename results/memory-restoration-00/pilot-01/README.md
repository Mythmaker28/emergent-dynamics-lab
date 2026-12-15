# MEMORY-RESTORATION-00 · pilote 01

**Deux mondes terminés sur deux.** À 16 pas, l’erreur quadratique du canal rapide baisse de 71,30 à 71,46 % dans les quatre comparaisons. Cette quasi-égalité recouvre deux trajectoires très différentes. Écriture coupée, le témoin intact perd une grande partie de son signal. Écriture active, la zone effacée reçoit surtout du signal nouvellement écrit.

![Erreur quadratique locale et amplitude projetée sur le motif initial](canal-rapide.png)

## Ce que mesure le rapprochement

Pour chaque monde, on efface les deux mémoires extensives dans neuf cellules fixes au pas 800. Le vecteur de référence $v$ contient les neuf concentrations d’un canal juste avant effacement. On calcule $A(x) = (x \cdot v)/(v \cdot v)$ sans modifier les poids en cours de route. Un vecteur effacé donne 0, la référence initiale donne 1. Cette projection signée peut être négative ou dépasser 1. Elle ne mesure aucune fraction de souvenirs conservés.

Au pas 816, le rapprochement sur cet axe vaut $A(d) + 1 - A(i)$ pour le champ endommagé $d$ et le témoin intact $i$. Le premier terme vient du site effacé, le second du déplacement du témoin. La colonne « Contraste » refait la projection après retrait de la moyenne de chaque vecteur. L’erreur quadratique moyenne (EQM) prend le témoin contemporain comme référence. Sa baisse relative est une autre mesure et ne se décompose pas par addition des colonnes.

| Monde | Canal | Écriture | Baisse EQM | A(d) | 1 − A(i) | Contraste de d |
|---|---|---|---:|---:|---:|---:|
| 101 | rapide | coupée | 71,46 % | 0,40 % | 46,18 % | 2,53 % |
| 101 | rapide | active | 71,42 % | 39,67 % | 6,88 % | 44,22 % |
| 102 | rapide | coupée | 71,42 % | 0,70 % | 45,85 % | 2,37 % |
| 102 | rapide | active | 71,30 % | 40,64 % | 5,80 % | 46,08 % |
| 101 | lent | coupée | 19,46 % | 5,14 % | 5,14 % | 7,96 % |
| 101 | lent | active | 19,43 % | 10,09 % | 0,17 % | 10,91 % |
| 102 | lent | coupée | 14,16 % | −1,95 % | 9,32 % | 7,60 % |
| 102 | lent | active | 14,11 % | 6,67 % | 0,68 % | 11,20 % |

101 et 102 désignent les graines 73125101 et 73125102. Les canaux rapide et lent sont m1 et m2. Un seul site par monde. Les quatre lignes de chaque monde partagent la même sauvegarde. Les 9 cellules sur 9 sont restées au-dessus du seuil dans chaque branche et les références sont restées mesurables. Aucune exclusion, aucun remplacement, aucun incident pilote.

## Quelles opérations contribuent au signal du site effacé ?

Contributions cumulées à A(d), en points de pourcentage de la projection initiale. Le transport inclut la variation de densité. Le lissage additionne diffusion et moyenne des voisins. Les termes nets de copie et retrait en concentration s’annulent à l’arrondi. Le masque et la saturation n’interviennent pas sur ces sites. Tous les termes extensifs restent séparés dans les fichiers.

| Monde | Canal | Écriture | Transport | Lissage | Écriture directe | Oubli |
|---|---|---|---:|---:|---:|---:|
| 101 | rapide | coupée | +0,32 | +0,23 | 0 | −0,15 |
| 101 | rapide | active | −0,29 | −0,24 | +51,97 | −11,76 |
| 102 | rapide | coupée | +0,52 | +0,44 | 0 | −0,26 |
| 102 | rapide | active | −0,03 | +0,03 | +52,67 | −12,03 |
| 101 | lent | coupée | +2,75 | +2,42 | 0 | −0,03 |
| 101 | lent | active | +2,75 | +2,38 | +5,01 | −0,05 |
| 102 | lent | coupée | −1,10 | −0,86 | 0 | +0,01 |
| 102 | lent | active | −1,17 | −0,93 | +8,81 | −0,03 |

- **Rapide, sans écriture.** Le déplacement du témoin explique 99,14 % et 98,49 % du rapprochement projeté. L’oubli dans le témoin contribue à lui seul à −42,49 et −42,61 points de son amplitude. L’effacement ne provoque ici qu’un faible retour aligné sur le champ d’origine.
- **Rapide, avec écriture.** Le signal du site effacé représente 85,22 % et 87,52 % du rapprochement projeté. Le terme direct d’écriture dépasse le retour net, car l’oubli et les flux agissent en même temps. Le témoin continue lui aussi à écrire.
- **Lent.** Dans le monde 102 sans écriture, la moyenne de la zone passe de −0,03357 avant effacement à +0,00283 au pas final, alors que le contraste centré se projette positivement sur le motif initial. Le signe opposé des deux projections illustre l’intérêt de conserver le champ entier. Un terme d’oubli projeté positif peut simplement atténuer un champ de signe opposé.

Les opérations existantes suffisent à fermer ces bilans. Ce sont des comptes sur les trajectoires effectivement suivies. La coupure de l’écriture modifie aussi les rétroactions. L’essai ne teste ni l’identification d’une histoire particulière, ni une fonction restaurée, ni la persistance d’un individu mobile. Il ne démontre ni réparation autonome ni impossibilité d’une telle réparation. Aucune fréquence ne peut être extrapolée à partir de ces deux mondes.

## Vérification et reprise

- [Manifeste gelé avant données](../../../research/mr00/manifest.json) au commit `5847fb1e36a431f64cd40d50682f52f4b72cb605`. Code testé au commit `dce4c8d55c35570a4570a446af82948dc7f7c225`. [Méthode et commandes](../../../research/mr00/README.md).
- [Inventaire](inventory.json), [chronométrage](timing.json), [valeurs calculées](endpoints.csv), détails des mondes [101](73125101.json) et [102](73125102.json). Les fichiers `*.npz.gz` contiennent les checkpoints complets, les fichiers `*-off.json.gz` et `*-on.json.gz` les deux canaux à chacun des 17 instants, y compris les motifs, flux, amplitudes, occupation et masse.
- 20,24 s pour le lot, plafonds de 120 s et 500 Mo. 2 mondes × 2 règles × 3 clones × 16 pas = 192 transitions instrumentées. Le sham partage l’archive du témoin après égalité bit à bit. Les 128 transitions distinctes de référence et de dommage ont été relues et vérifiées, soit 1 048 576 couples cellule-canal-pas. Écart absolu maximal de fermeture par cellule de 1,11 × 10⁻¹⁶ en concentration et 4,16 × 10⁻¹⁷ en quantité extensive.
- L’archive séparée `MR00-cellwise.zip` contient 136 NPZ, dont 8 états de départ. Elle est régénérable depuis le dépôt. Chaque NPZ a son empreinte dans le JSON du monde. Une réexécution des mêmes graines et la relecture complète ont reproduit les résumés scientifiques et les 349 416 246 octets de l’archive. SHA-256 du ZIP obtenu dans cet environnement `1e6ac0f126041687eb3c8a57c363df6f15f026312298a006531aba6edbfc3e4b`.
- **Prochaine question.** À état initial apparié, l’écriture après effacement conserve-t-elle une différence entre deux histoires antérieures, ou reconstruit-elle surtout une réponse commune au milieu présent ? Geler d’abord les historiques, le contrôle du milieu et la lecture. Cette question dépasse le lot exécuté.

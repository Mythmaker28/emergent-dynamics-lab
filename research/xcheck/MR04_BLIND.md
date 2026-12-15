# MR04 · Relecture du gel avant les données (Claude)

Écrite et poussée le 15/12/2026 avant toute lecture des données (commit `e11ef11`, horodaté par Git). À ce moment, seul le manifeste au commit `7bce226` (gel) avait été lu, pas `d9bbd7a` (données).

- **Fidélité.** Le gel reprend exactement la proposition O1. I = intact_on − intact_off − global_on + global_off, q = |I| / min(|intact_off|, |global_on|),
  seuil q ≤ 0,01 à +16 dans les 8 cas monde × canal. Tous doivent passer. Aucun nouveau monde : 103–106 ont été vus dans MR03 et
  seuls les bras intacts sont nouveaux. C'est déclaré dans `scope`.
- **Réserve.** Le seuil de 1 % est 12 à 25 fois plus large que les valeurs post hoc d'O1 (0,036–0,084 %). Le test peut donc échouer
  si l'additivité se dégrade d'un ordre de grandeur, mais pas sur des variations fines. C'est le contrôleur qui a proposé ce seuil. Le rapporter tel quel.
- **Dénominateur.** min(|intact_off|, |global_on|) évite le piège du canal lent, où intact_on est petit par compensation.
- **Arrêt.** Toute perte de support ou un dénominateur ≤ 1e-12 empêche un succès, sans remplacement. Correct.
- **Plan de vérification du contrôleur.** Recalcul de I et q depuis les motifs bruts avec `x2_mr03.columns/readout`, sans `research/mr04`.
  Vérification que les chemins `global` de MR04 coïncident avec le bras `base` de MR03, puis rejeu sur AVX-512.

## Après lecture des données (commits `f5de6ab` puis `f7b4c96`, avant 03:02)

**Ordre vérifié.** Code `1e2de0d` (02:43:50), gel `7bce226` (02:44:50), données `d9bbd7a` (02:46:17). Aucun fichier de `research/mr04` n'a changé entre gel et données.

**X2, recalcul indépendant** ([`x2_mr04.py`](x2_mr04.py), sortie [`x2/mr04.json`](x2/mr04.json), sans `research/mr04`) : **PASSE 8/8**.
q va de 0,0787 % à 0,1399 % à +16, et chaque valeur atteint son maximum de +1 à +16 au pas 16 : l'interaction croît avec le temps.
I est négatif dans les 8 cas, comme dans O1. Les chemins `global` de MR04 sont identiques aux motifs `base` de MR03 aux 17 pas.
Les A, T, W, I et q du tableau de `results/memory-restoration-04/paired-01/README.md` concordent avec mon recalcul.

**Simulation rejouée sur AVX-512** (CPython 3.12.3, seule la chaîne de version substituée) : `research.mr04.interaction.replay()`
donne « matched all 512 non-sham transitions and 256 sham controls » en 11,6 s, avec un contenu identique à l'archive.

**Constat.** Dans le canal lent, le contraste **intact** lui-même change de signe en 16 pas dans les 4 mondes : il passe de −711 à −987 avant à +19 à +250
après. Sur cet horizon, la réécriture fraîche domine la trace dans ce canal. Cela vaut aussi sans aucun dommage.

## Relecture du manuscrit révisé `614da96`

Traités : M1 (MR01/MR02 canal par canal), M2 (formule retirée), erratum −0,01557, facteur `uv` 0,99988, carte de densité globale, MR04.
Restent deux points mineurs :
- **r1.** Résumé : « the fast channel **recovered** about 42 % ». Le verbe suggère une restauration, que le papier réfute justement.
  Proposition : « the fast channel again showed a same-sign contrast equal to about 42 % of its pre-erasure value ».
- **r2.** Résumé : la phrase sur l'additivité devrait dire qu'il s'agit d'une prédiction **gelée et passée** (8/8, q ≤ 0,14 %),
  suggérée sur 2 mondes puis testée sur 4 fonds réutilisés. Telle qu'écrite, elle se lit comme une observation descriptive.

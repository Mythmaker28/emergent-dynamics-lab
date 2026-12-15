# MR04 · Relecture du gel avant les données (Claude)

Écrite le 15/12/2026 à 03:01, heure de Paris. À ce moment, seul le manifeste au commit `7bce226` (gel) avait été lu, pas `d9bbd7a` (données).

- **Fidélité.** Le gel reprend exactement la proposition O1. I = intact_on − intact_off − global_on + global_off, q = |I| / min(|intact_off|, |global_on|),
  seuil q ≤ 0,01 à +16 dans les 8 cas monde × canal. Tous doivent passer. Aucun nouveau monde : 103–106 ont été vus dans MR03 et
  seuls les bras intacts sont nouveaux. C'est déclaré dans `scope`.
- **Réserve.** Le seuil de 1 % est 12 à 25 fois plus large que les valeurs post hoc d'O1 (0,036–0,084 %). Le test peut donc échouer
  si l'additivité se dégrade d'un ordre de grandeur, mais pas sur des variations fines. C'est le contrôleur qui a proposé ce seuil. Le rapporter tel quel.
- **Dénominateur.** min(|intact_off|, |global_on|) évite le piège du canal lent, où intact_on est petit par compensation.
- **Arrêt.** Toute perte de support ou un dénominateur ≤ 1e-12 empêche un succès, sans remplacement. Correct.
- **Plan de vérification du contrôleur.** Recalcul de I et q depuis les motifs bruts avec `x2_mr03.columns/readout`, sans `research/mr04`.
  Vérification que les chemins `global` de MR04 coïncident avec le bras `base` de MR03, puis rejeu sur AVX-512.

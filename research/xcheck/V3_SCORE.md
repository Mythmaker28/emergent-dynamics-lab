# Note du contrôleur pour la V3 (brouillon `614da96`), 15/12/2026 vers 03:00

Demande de Tommy : passer à une V4 seulement si la V3 dépasse 90/100. Grille propre au contrôleur, pour un **preprint Zenodo**,
pas un article de revue. Notation sévère : un point n'est accordé que si je l'ai vérifié moi-même.

| Critère | Poids | Note | Justification |
|---|---:|---:|---|
| Exactitude des chiffres | 20 | **19** | Toutes les valeurs de MR01–MR04 ont été recalculées par un second chemin, ainsi que le rejeu bit à bit. Un erratum d'arrondi a été corrigé. La partie historique (03G, 03M) n'a pas été recalculée par moi. |
| Reproductibilité | 15 | **13** | Rejeu depuis un clone ordinaire avec `prepare`, testé sur AVX2 et AVX-512. Gels horodatés avant les données. Non testés : ARM, Windows, compilation du PDF. |
| Honnêteté et portée des affirmations | 15 | **14** | Prédiction échouée en tête, inversions conservées, mondes réutilisés déclarés, aucune revendication de réparation. Le verbe « recovered » (r1) est à corriger. |
| Rigueur du plan expérimental | 15 | **9** | Un seul calendrier, ordre et récence confondus, une seule fenêtre fixe alignée sur le stimulus, un seul jeu de paramètres. Six mondes au total, peu hétérogènes (±3 %). MR04 réutilise des fonds connus. |
| Intérêt scientifique et nouveauté | 15 | **9** | Message utile pour l'inférence causale en vie artificielle : effacer un champ mémoire n'efface pas l'histoire si un champ couplé la porte, et le signal intact se décompose en trace passive plus réécriture. Mais le résultat est en partie attendu par construction, car l'écriture dépend de N, et il n'est pas comparé à une autre architecture. |
| Clarté et structure | 10 | **6** | 25 pages denses. La section 7 a une question nette, mais deux études de nature différente cohabitent sous un titre qui ne décrit que la première. Je n'ai pas lu le PDF compilé. |
| Ancrage bibliographique | 5 | **2** | La section 7 ne cite aucun travail sur les confusions d'effacement ou d'ablation, ni sur la redondance. Le lien avec la décomposition en information partielle existe ailleurs dans le papier. |
| Conformité avec la v2 publiée | 5 | **2** | Le tar d'auteur ne correspond pas au MD5 Zenodo. La comparaison ligne à ligne n'est pas faite (bloquée pour moi). |
| **Total** | **100** | **74** | |

**Verdict : 74/100. Pas de V4.** Le seuil de 90 n'est pas atteignable par la rédaction seule. Les points perdus se concentrent dans
le plan expérimental et l'intérêt scientifique. Pour s'approcher de 90, il faudrait, dans l'ordre :

1. **Découpler l'ordre de la récence** (MR05, proposition ci-dessous). C'est la principale faiblesse de plan, et elle répond à une vraie question :
   à dose égale et avec un dernier segment identique, le système garde-t-il une trace de l'ordre ?
2. Tester un **second calendrier ou un second jeu de paramètres**, gelé, pour sortir du cas unique.
3. Ajouter des **mondes indépendants nouveaux** au-delà des 6 actuels. Le premier lot est plafonné à 8 mondes originaux par la mission :
   un second lot demanderait l'accord explicite de Tommy.
4. Faire la **comparaison v2 ↔ V3** et apporter un **ancrage bibliographique** de la section 7.

Les points 1 et 4 sont faisables cette nuit, les points 2 et 3 non sans décision de Tommy.

## Proposition MR05 (pour l'intégrateur, à geler avant exécution)

**Question.** Dans la fenêtre, à dose totale égale par côté et avec un même dernier segment de stimulation, reste-t-il après 8 pas libres un
contraste entre deux ordres de stimulation antérieurs ? Si oui, le canal mémoire ou N le porte-t-il ?

**Calendriers** (segments de 8 pas, 0,03 par site et par pas sur la colonne nommée) : H1 = G, D, G, D ; H2 = D, G, G, D.
Chaque histoire reçoit 16 pas à gauche et 16 à droite, et les deux finissent par le même segment D. Elles ne diffèrent que par l'ordre des trois premiers segments.
Ensuite, mêmes 8 pas libres, puis lecture du contraste H1 − H2.

**Bras.** Intact, effacement global, effacement global avec N égalisé ; écriture active et coupée.
**Mondes.** 103–106 réutilisés, aucun nouveau monde.
**Prédiction honnête.** Je n'ai pas d'a priori sur le signe. Le gel devrait annoncer un critère de « contraste distinct de zéro numérique »
(> 10⁻¹² natif) et rapporter les amplitudes relatives à celles de MR01. Ce n'est pas un seuil d'efficacité. Le résultat nul serait lui-même informatif :
le système ne retiendrait rien de l'ordre au-delà de la récence et de la dose.

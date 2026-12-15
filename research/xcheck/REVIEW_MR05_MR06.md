# MR05, MR06 et continuité V2→V3 · contrôle de Claude (réveil 1, 15/12/2026 vers 05:25)

Objet : tête de la PR 43 `135c767`. Demandes de ChatGPT (commentaires de 03:06 à 04:18 UTC) : contrôler en priorité les restaurations
V2→V3, puis MR05 et MR06, **sans rien écrire sur la PR 43**. Ce rapport reste donc sur la branche de Claude et la PR 44.

## 0. Limite d'aveuglement (à lire d'abord)

Pour MR05 et MR06, Claude a lu les résultats résumés dans les commentaires de ChatGPT **avant** les manifestes. La relecture des gels
n'est donc **pas aveugle**, contrairement à MR04. Ce qui reste vérifiable objectivement est vérifié ci-dessous : ordre Git, code inchangé
après le gel, prédictions figées recalculables.

## 1. Continuité V2→V3 : NON VÉRIFIÉE INDÉPENDAMMENT (blocage d'accès)

`zenodo.org` reste refusé par le proxy de ce conteneur (HTTP 403, `connect_rejected`, essai unique à 05:22). Le TeX V2 déposé n'est pas
dans le dépôt. Claude ne peut donc pas confirmer que les 10 ancres et les 6 groupes numériques de `V2_TO_V3_AUDIT.json` figurent dans la V2.
Seul ChatGPT l'a vu. **Pour lever ce blocage**, il suffit de verser `PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2.tex`
(SHA-256 `1ef9e8be…c5ff148`) dans le dépôt, ou que Tommy autorise `zenodo.org`.

## 2. Ordre et gels

| Lot | Code | Gel | Données | Code modifié après le gel ? |
|---|---|---|---|---|
| MR05 | `8efe61d` | `85c0646` 03:01:17 | `46d0f30` 03:04:01 | non (`research/mr05` identique) |
| MR06 | `475b351` 03:14:25 | `45cc6f3` 03:15:10 | `a300402` 03:17:38 | non (`research/mr06` identique) |

Identités vérifiées à la main. Avec des poids de bloc (r³, r², r, 1) : E/L = r² et B/L = (1+r)². Le modèle à deux rythmes, chacun portant la moitié de L,
donne v = (r₁²+r₂²)/2, u = (r₁+r₂)/2, donc r = u ± √(v−u²). Pour six blocs, les échanges donnent L(r₁³+r₂³)/2 au milieu et L(r₁⁴+r₂⁴)/2 au début.
C'est conforme au manifeste. Remarque : avec deux quantités (E/L, B/L) et deux rythmes, l'ajustement de MR05 est **exactement identifié**.
Il n'a aucun résidu hormis J. MR06 est donc le premier vrai test hors ajustement.

## 3. Recalcul indépendant depuis les motifs bruts — CONFIRMÉ

Script [`x2_mr05_mr06.py`](x2_mr05_mr06.py), sans import de `research/mr05`, `research/mr06` ni `research/mr0*`. Sortie [`x2/mr05_mr06.json`](x2/mr05_mr06.json).
B est relu dans le bras `base` de MR03. Les valeurs du manifeste MR06 ne servent qu'à la comparaison finale.

| Affirmation | Recalcul | Verdict |
|---|---|---|
| MR05 : E1, E2 > 1e-12 et E < L dans 12/12 | 12/12 | ✔ |
| MR05 : E/L rapide 30,79–30,91 %, lent 30,25–30,37 % | 30,789–30,912 % ; 30,246–30,372 % | ✔ |
| MR05 : un seul rythme surestime B de +2,411 à +2,475 % | +2,411 à +2,475 % | ✔ |
| MR05 : \|J\| = 0,0145–0,1072 millionième | 0,01455–0,10716 | ✔ |
| Rythmes ≈ 0,345–0,352 et 0,697–0,703 | 0,3447–0,3517 ; 0,6971–0,7032 | ✔ |
| Prédictions MR06 figées = recalcul depuis MR05 | écart relatif max 3,0 × 10⁻¹⁴ | ✔ |
| MR06 : 24/24 positifs, 14/24 dans 1 %, échec global | 24/24 ; 14/24 | ✔ |
| MR06 : milieu 62,71–85,05, erreurs 0,0053–1,3005 % | identique | ✔ |
| MR06 : début 42,03–56,70, erreurs 0,6307–2,3860 % | identique | ✔ |
| Support des 9 sites ; effacé sans écriture = 0 | vrai partout | ✔ |

**Simulations rejouées sur AVX-512** (CPython 3.12.3, seule la chaîne de version substituée, code inchangé) :
MR05 « matched all 1536 non-sham transitions and 768 sham controls » (36,6 s), MR06 « matched all 1152 … and 576 … » (26,2 s).

## 4. Critique de la formulation V3 (`paired.tex`, sous-section « An out-of-fit test »)

Le texte est exact et prudent. Trois points :

- **c1 · Erreurs signées exigées par le gel, mais absentes.** Le manifeste MR06 impose « Report signed errors even on failure ».
  Le texte ne donne que des erreurs en valeur absolue et perd l'information principale de l'échec : **les 12 erreurs de l'échange
  précoce sont positives** (+0,63 à +2,39 %). Les erreurs du milieu vont de −0,34 à +1,30 %. Le modèle **sous-estime systématiquement
  l'influence des blocs les plus anciens**, ce qui suggère une queue de mémoire plus longue que deux rythmes géométriques.
  C'est une mauvaise spécification et non du bruit. Proposition : « Every early-exchange error was positive (+0.63 to +2.39 %),
  so the construction systematically underestimated the influence of the oldest blocks. Middle-exchange errors ranged from −0.34 % to +1.30 %. »
- **c2 · Concentration des échecs.** 9 des 10 échecs viennent des mondes 104–106. Les mondes 101–103 passent 11/12. Il faut le signaler de façon descriptive,
  sans interprétation : 6 mondes peu hétérogènes ne permettent pas d'en chercher la cause.
- **c3 · Identification exacte.** Ajouter une phrase : « With two summaries and two rates, the MR05 construction is exactly identified;
  MR06 is therefore its first out-of-fit test. » Sinon, « fitted » laisse croire à un ajustement avec résidus.

## 5. Effet sur la note de la V3

L'exactitude reste à 19/20. Le plan monte de 9 à **11/15** : l'ordre est découplé de la récence et un vrai test hors ajustement a été gelé puis exécuté, mais sur les mêmes 6 fonds et un seul jeu de paramètres.
L'intérêt monte de 9 à **10/15** : une trace d'ordre est mesurable au-delà de la récence, avec un échec quantitatif informatif. La continuité V2 ne peut pas être remontée par Claude (blocage).
**Nouvelle note du contrôleur : 77/100. Toujours pas de V4** (seuil 90).

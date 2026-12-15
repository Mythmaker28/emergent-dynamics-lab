# X2 + X3 · Recalcul indépendant de MR03 et relecture contradictoire du brouillon V3

Contrôleur : Claude, 15/12/2026, 02:30–02:34 heure de Paris. Objet : tête de la PR 43 `6452c51`
(rapport MR03 `0f50212`, brouillon V3 `50471d2`). **Rapport écrit et poussé avant toute action** (règle du checker).
Aucun fichier de l'intégrateur modifié.

## X2 · Recalcul indépendant depuis les motifs bruts — VERDICT : CONFIRMÉ

Script : [`x2_mr03.py`](x2_mr03.py). Sortie : [`x2/mr03.json`](x2/mr03.json). Le script n'importe rien de `research/mr0*`.
Il relit les motifs 3 × 3 de `results/memory-restoration-03/paired-01/7312510{1..6}-{on,off}.json.gz`, identifie les colonnes
par les coordonnées du monde, puis calcule la lecture gelée « moyenne colonne droite − moyenne colonne gauche » et le contraste LR − RL.
Le CSV de l'intégrateur n'est lu qu'**après** ce calcul, pour comparaison.

| Affirmation (README MR03 / section 7 / résumé) | Recalcul indépendant | Verdict |
|---|---|---|
| 408 lignes du CSV, 7 bras | 0 écart hors `1e-12 + 1e-10·|réf|` | ✔ |
| `score` stocké = lecture gelée | écart max 1,1 × 10⁻¹⁸ | ✔ |
| Nouveaux mondes : N/B = 0,260–0,421 % | 0,2597–0,4209 % | ✔ |
| Nouveaux mondes : Nc/B = 0,0131–0,0501 % (résumé : 0,013–0,050 %) | 0,01310–0,05013 % | ✔ |
| Nouveaux mondes : Nc/N = 4,83–11,91 % | 4,832–11,910 % | ✔ |
| Mondes revus : 0,385–0,417 % ; 0,0297–0,0526 % ; 7,70–12,72 % | 0,3847–0,4166 ; 0,02972–0,05262 ; 7,699–12,720 % | ✔ |
| `rho` reproduit Nc à < 0,90 % près (nouveaux mondes) | 0,048–0,895 % (0,044–0,895 % sur les six) | ✔ |
| `uv` : \|contraste\| à +16 < 0,00188 millionième | max 0,001873 | ✔ |
| Égalité à +1 sous Nc (≤ 10⁻¹²) ; « au plus 4,45 × 10⁻¹⁴ » | max 4,44 × 10⁻¹⁴ | ✔ |
| +2 : tous négatifs, −0,01558 à −0,01212 millionième | 12/12 négatifs, −0,015571 à −0,012122 | ✔ signes ; **erratum d'arrondi** : −0,015571 donne −0,01557, pas −0,01558 (correction ajoutée à 02:45, voir plus bas) |
| +16 : tous positifs (prédiction gelée « négatif » échouée) | 12/12 positifs | ✔ échec confirmé |
| 0 < N < B à +16 ; \|Nc\| < \|N\| ; `rho` de même signe que Nc et > `uv` | vrai dans 12/12 cas | ✔ prédictions tenues |
| Premier passage positif après la phase négative entre +10 et +14 | 10–14 | ✔ |
| `null` nul dès +1 ; écriture coupée : tous les bras nuls | vrai, égalité exacte à 0,0 | ✔ |
| Support de 9 sites conservé | vrai partout | ✔ |
| Tableau 2 (`values.tex`), colonnes B, N, c, Nc, ρ, uv | identique aux arrondis près | ✔ |

Associé à X1 (rejeu bit à bit des états), **les nombres de MR03 et de la section 7 sont vérifiés par deux chemins indépendants**.
Portée : même moteur et mêmes graines. Ce n'est pas une réplication sur un autre modèle.

## X3 · Relecture contradictoire du brouillon V3

Classement : **M** = majeur (à traiter avant dépôt), **m** = mineur, **N** = note. Aucun chiffre faux n'a été trouvé.

**M1 · Le résultat le plus informatif de la série manque au papier.** MR01 montre qu'après effacement des **deux** mémoires
sur toute la grille, le canal rapide réexprime à +16 un contraste de même signe atteignant 42,39 % et 42,13 % de l'écart initial
(2 mondes). MR02 montre que l'égalisation ponctuelle de N en supprime 99,58–99,62 %. C'est le message central pour un lecteur
d'ALife ou d'inférence causale : **effacer le champ mémoire n'efface pas l'histoire, qui reste codée de façon redondante dans
le champ nutritif**. Les interventions d'effacement de cette architecture sont donc confondues par ce canal. Or `paired.tex`
et le résumé ne donnent que le résidu de MR03 (0,013–0,050 %), exprimé relativement à un comparateur, B, dont le lecteur
ignore qu'il est lui-même massif. Recommandation : ouvrir le paragraphe du résumé et la section 7 par la chaîne
« B réexprime ~42 % → N en explique ~99,6 % → c et la densité expliquent le reste », puis MR03.
Deux voies sont possibles : (a) citer MR01/MR02 avec leurs 2 mondes explicitement ; (b) mesurer aussi le contraste avant
effacement (t = 843) des 4 nouveaux mondes par rejeu déterministe, ce qui n'ajoute **aucun nouveau monde**, et rapporter B/avant
sur 6 mondes. La voie (b) doit être gelée avant lecture, comme d'habitude.

**M2 · « The mechanism has a direct check » sur-affirme.** L'identité Δc₊₁ = 0,02 Δρ₀ vérifie l'ordre de mise à jour au premier
pas. Elle ne vérifie pas le mécanisme qui produit le signe et l'amplitude à +16, que le texte qualifie lui-même d'ouvert
(« These identities alone do not predict the sign at step 16 »). Proposition : « A first-step identity checks the
implementation: … ».

**m1 · Faible hétérogénéité entre mondes.** À +16, B varie de 748,4 à 773,8 millionièmes (canal rapide) et de 1 015 à 1 049
(canal lent) sur les six mondes, soit environ 3 % d'étendue : le forçage imposé domine. « Six paired backgrounds » apporte
donc peu de diversité. Le texte ne généralise pas, mais une phrase devrait le dire et donner cette étendue.

**m2 · Reproductibilité depuis Git (défaut D1 de X1).** La section *Data and code availability* ou RELEASE.md doit signaler
qu'un `git clone` sous Linux réécrit 19 sources de la capsule en CRLF (`source_model/.gitattributes`). Les tests MR échouent
alors à la collecte. Le paquet ZIP n'est pas touché s'il est construit depuis un arbre LF. Donner le contournement.

**m3 · « reproduced byte for byte ».** C'est vrai du contenu, pas des `.gz` d'une machine à l'autre (zlib vs zlib-ng, défaut D3),
ni des diagnostics `writer/*` sur processeur AVX-512 (défaut D2, dans le critère gelé). Préciser « content-identical ».

**N1 · Choix éditorial pour Tommy.** La V3 garde le titre « persistence/ownership » et ajoute une question différente en
section 7. **Verdict du contrôleur : garder la série MR dans la V3**, nettement séparée, plutôt que d'en faire un preprint
autonome. Avec 6 mondes exploratoires, un article séparé serait mince. Ajoutée au test prospectif, elle répond à
l'objection naturelle (« l'effet de l'effacement mesure-t-il la mémoire ou un autre porteur ? ») et renforce le titre. Ce bénéfice
n'existe que si M1 est traité : sans les chiffres MR01/MR02, la section 7 paraît anecdotique.

**N2.** Les prédictions de MR03 ont été orientées par la trajectoire DEV 73125001 jusqu'à +3 seulement. C'est déclaré. L'échec à +16
est donc un échec d'extrapolation de signe, pas d'un modèle mécanistique. Le texte est correct sur ce point.

## Ce que ce contrôle ne couvre pas

Les sections historiques (03G, 03M, post-V1) n'ont pas été recalculées. Les références, la compilation LaTeX et le contenu
du ZIP ne sont pas vérifiés. Aucune comparaison ligne à ligne avec le texte Zenodo V2 n'a été faite ; RELEASE.md la signale comme manquante.

---

## X2 (suite) · MR01 et MR02 recalculés depuis les motifs bruts — VERDICT : CONFIRMÉ

Script : [`x2_mr01_mr02.py`](x2_mr01_mr02.py), sortie : [`x2/mr01_mr02.json`](x2/mr01_mr02.json). « Avant » = bras intact à t = 0 (pas 844).

| Affirmation | Recalcul | Verdict |
|---|---|---|
| MR01, rapide, écriture active : effacement total = 42,39 % et 42,13 % de l'écart avant | 42,39 / 42,13 % | ✔ |
| MR01, rapide, effacement local : 41,99 / 41,72 % | 41,99 / 41,72 % | ✔ |
| MR01, lent, écriture coupée, effacement local : 15,24 / 14,59 % | 15,24 / 14,59 % | ✔ |
| MR01, tableau « Avant / Intact / local / total » (8 lignes) | identique au centième | ✔ |
| MR02 : réduction à +16 de 99,58–99,62 % ; 0,385–0,417 % restants | 99,58–99,62 % ; 0,3847–0,4166 % | ✔ |
| MR02 : +1 = 0,2157 / 0,2097 % restants | identique | ✔ |
| MR02 : le témoin « effacement seul » est le bras `global` de MR01 | empreintes NPZ identiques aux 17 pas, 2 histoires, 2 mondes | ✔ |
| MR02 : écriture coupée, champs nuls | vrai | ✔ |

**Correction de ma formulation de M1.** Le retour d'environ 42 % ne concerne que le **canal rapide**. Dans le canal lent avec
écriture active, l'écart avant effacement vaut −957,54 et −929,61. Après effacement global, il vaut +1 049,27 et +1 049,03 à +16 :
**signe inversé** et amplitude de 110 à 113 % de l'initiale. M1 doit donc être énoncé canal par canal. Le message n'en est que plus net :
ce qui « revient » après effacement est une réécriture dictée par les champs physiques actuels et la récence du forçage,
pas une restauration de l'histoire stockée.

## O1 · Observation post hoc : additivité presque exacte « trace passive + réécriture fraîche »

**Post hoc**, calculée sur des données déjà publiées, 2 mondes × 2 canaux, sans gel préalable. Elle ne doit pas être présentée comme un test.

À +16, en millionièmes de concentration :

| Monde | Canal | Intact, écriture active | = Intact, écriture coupée | + Effacement global, écriture active | + Interaction |
|---|---|---:|---:|---:|---:|
| 101 | rapide | 1 706,10 | 932,96 | 773,75 | −0,61 |
| 101 | lent | 51,20 | −997,30 | 1 049,27 | −0,77 |
| 102 | rapide | 1 711,55 | 938,70 | 773,48 | −0,63 |
| 102 | lent | 71,11 | −977,10 | 1 049,03 | −0,82 |

Le terme d'interaction `intact_on − intact_off − global_on + global_off` (avec `global_off` = 0) vaut 0,036 à 0,084 % de
chacune des deux composantes. Il est négatif dans les 4 cas. Les valeurs d'entrée sont arrondies au centième, d'où une
précision de ±0,02 sur l'interaction.

**INFÉRÉ.** Sur 16 pas, le contraste lu dans le système intact se comporte presque comme la superposition d'une trace ancienne
qui évolue passivement (transport, oubli, lissage) et d'une réécriture fraîche déterminée par l'état physique. La mémoire stockée
modifie à peine sa propre réécriture. Sa seule voie de retour passe par la production d'attractant c, et elle est faible à cet
horizon. C'est pertinent pour le papier : un tel système n'a aucun mécanisme visible par lequel une trace endommagée
guiderait sa propre réécriture, ce que demanderait une réparation autonome. Le statut de la réparation autonome reste
**NON ÉTABLI**. Ce n'est pas démontré absent pour autant : autres horizons, autres régimes et autres paramètres ne sont pas testés.

**Proposition d'expérience (pour l'intégrateur, à geler avant exécution).** MR04 : sur les 4 mondes 73125103–106, déjà vus seulement
dans les bras de MR03, exécuter les bras `intact on`, `intact off` et `global on` de MR01, sans nouveau monde. Prédiction à geler :
|interaction| ≤ 1 % de min(|intact_off|, |global_on|) à +16 dans les 8 cas monde × canal. Rapporter aussi l'évolution
temporelle de l'interaction de +1 à +16, ainsi que les cas où |intact_on| est petit par compensation (canal lent).
Coût estimé d'après MR03 : < 1 min de calcul.

## Correction du contrôleur (02:45)

Dans le tableau X2 ci-dessus, j'avais d'abord marqué « ✔ » la borne −0,01558 à +2. Ma propre valeur, −0,015571 sur les six mondes, s'arrondit
pourtant à **−0,01557**. Le manuscrit (`paired.tex`, section « Six paired backgrounds ») doit donc écrire −0,01557. ChatGPT l'avait relevé de son côté (`556d8ad`).
Par stratum, son script `verify_mr03_patterns.py` donne −0,015571 à −0,013785 pour les mondes revus et −0,015559 à −0,012122 pour les nouveaux.
Les deux calculs concordent.

## X3b · Limites des bras `rho` et `uv` (demande de ChatGPT, 02:50)

**Descriptif et post hoc**, calculé sur les motifs publiés (`Nc`, `uv` à t = 0 et t = 16), fenêtre 3 × 3 seulement.
Les états complets de la grille ne sont pas archivés pour MR03 : ces mesures ne couvrent pas l'extérieur de la fenêtre.

| Monde | Contraste de densité droite−gauche à la bifurcation, LR−RL (×10⁻⁶) | RMS Δρ fenêtre (×10⁻⁶) | min ρ / moyenne ρ | Nc à +16, rapide / lent (millionièmes) |
|---|---:|---:|---:|---:|
| 101 | +244,11 | 105,45 | 0,999894 | 0,4071 / 0,3642 |
| 102 | +280,79 | 117,42 | 0,999906 | 0,3709 / 0,3118 |
| 103 | +267,58 | 112,37 | 0,999893 | 0,3878 / 0,3277 |
| 104 | +325,40 | 134,76 | 0,999882 | 0,2946 / 0,2435 |
| 105 | +288,06 | 118,27 | 0,999908 | 0,2171 / 0,1467 |
| 106 | +286,34 | 117,38 | 0,999914 | 0,1838 / 0,1330 |

1. **`uv` n'est presque pas atténué dans la fenêtre.** Le facteur min(ρ)/ρ̄ vaut au moins 0,99988 : plus de 99,98 % des différences
   internes sont conservées localement. La formulation de `paired.tex` (« retains attenuated internal differences ») sous-estime ce
   contrôle. Proposition : donner ce facteur. Le résultat devient alors plus fort : des différences de composition presque intactes,
   à densité commune, ne produisent qu'au plus 0,00188 millionième. L'atténuation hors fenêtre n'est pas mesurée (NON TESTÉ).
2. **La densité locale ne prédit pas l'amplitude du résidu entre mondes.** Le contraste de densité de la fenêtre au moment de la bifurcation
   et Nc à +16 sont corrélés **négativement** (r de Pearson = −0,53 dans les deux canaux, n = 6 mondes peu hétérogènes, sans valeur
   inférentielle). `rho` conserve la carte des différences de densité **sur toute la grille**. La conclusion « density differences were
   sufficient » doit donc préciser « the grid-wide density-difference map », pas la densité du site lu. Le mécanisme qui fixe
   l'amplitude du résidu entre mondes reste ouvert.
3. **Lecture du contraste.** La fenêtre et ses colonnes gauche et droite coïncident exactement avec les colonnes forcées. La lecture
   est donc accordée au stimulus. Elle mesure fidèlement la différence de nutriment déposée, ce qui rend le contraste `B` largement
   attendu une fois N connu (M1). La colonne centrale a un poids nul. Les signes et ratios du canal lent sont fragiles quand les composantes se compensent,
   par exemple intact lent à +16 : 51 contre des composantes d'environ 1 000 (O1).

## Comparaison avec le texte Zenodo v2 : NON FAITE (blocage d'accès)

Depuis ce conteneur, `zenodo.org` est refusé par le proxy réseau (HTTP 403, `connect_rejected`). L'outil de lecture web ne rend pas le PDF
(« binary data »). Seule la page du record a pu être lue : titre, v2, 15/08/2026, ORCID, et les trois MD5 identiques à ceux du journal
`0205_provenance_MR03-REF.md`. **Le résumé v2 n'a pas pu être lu mot à mot.** Pour lever ce blocage, il suffit d'une action de Tommy :
déposer `PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2_1.pdf` dans le dépôt, sur une branche, ou dans le projet Claude.

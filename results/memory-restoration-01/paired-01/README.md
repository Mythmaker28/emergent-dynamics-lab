# MEMORY-RESTORATION-01 · deux histoires de même dose

**Le contraste du canal rapide réapparaît même quand les deux champs de mémoire ont été effacés partout.** Avec écriture coupée, le canal lent donne un autre résultat. En conservant la mémoire à l’extérieur du site, le contraste local retrouve environ 15 % de son amplitude initiale et garde son signe dans les deux mondes. Sans cette réserve, les deux champs restent exactement nuls.

![Écart entre les deux histoires selon le lieu de l’effacement et la règle d’écriture](histoires.png)

## Ce que chaque comparaison permet de dire

Les deux mondes sont ceux de [MR00](../../memory-restoration-00/pilot-01/README.md), déjà observés. Les trajectoires avec stimulation sont nouvelles. Le [manifeste](../../../research/mr01/manifest.json) a été enregistré et relu avant leur exécution. Il fixe deux histoires par monde et une lecture sans apprentissage.

Dans chaque monde, on repart deux fois de la même sauvegarde au pas 800. Pendant 16 pas, trois cellules de gauche reçoivent chacune 0,03 unité de nutriment par pas. Pendant les 16 pas suivants, les trois cellules de droite en reçoivent autant. L’autre histoire inverse les deux phases. Les deux histoires finissent par quatre pas identiques de stimulation bilatérale puis huit pas sans apport externe. Chaque cellule stimulée a reçu 0,54 unité, soit 3,24 unités par histoire. L’absorption réelle dépend du moteur. L’ordre reste confondu avec la récence de la stimulation de chaque côté.

Au pas 844, on conserve le champ intact, on effectue un geste sans dommage (sham), ou on efface les deux mémoires extensives dans neuf cellules ou dans toute la grille. Un cinquième bras croise les traces extérieures. On compare chaque branche à écriture coupée et active, séparément, jusqu’au pas 860. L’environnement évolue librement après l’intervention.

Pour chaque canal, la lecture est la moyenne des concentrations à droite moins la moyenne à gauche dans la zone fixe. Le lecteur n’a accès qu’aux neuf valeurs. Les étiquettes sont utilisées ensuite pour calculer **Δ = lecture gauche→droite moins lecture droite→gauche**. Les tableaux rapportent Δ en millionièmes d’unité de concentration du modèle. La colonne « Avant » précède l’effacement. Juste après effacement, Δ est nul dans les trois bras endommagés. Le reste du tableau correspond à +16 pas.

| Monde | Canal | Écriture | Avant | Intact | Effacement local | Effacement total |
|---|---|---|---:|---:|---:|---:|
| 101 | rapide | active | +1 825,31 | +1 706,10 | +766,50 | +773,75 |
| 102 | rapide | active | +1 836,13 | +1 711,55 | +765,97 | +773,48 |
| 101 | rapide | coupée | +1 825,31 | +932,96 | −7,12 | 0 |
| 102 | rapide | coupée | +1 836,13 | +938,70 | −7,39 | 0 |
| 101 | lent | active | −957,54 | +51,20 | +903,12 | +1 049,27 |
| 102 | lent | active | −929,61 | +71,11 | +913,26 | +1 049,03 |
| 101 | lent | coupée | −957,54 | −997,30 | −145,94 | 0 |
| 102 | lent | coupée | −929,61 | −977,10 | −135,59 | 0 |

- **Rapide, écriture active.** Le rapport Δ local / Δ avant vaut 41,99 % et 41,72 %. L’effacement total donne 42,39 % et 42,13 %. Les autres champs suffisent donc à alimenter un contraste de même signe par réécriture. La quantité est légèrement supérieure quand on retire la mémoire extérieure. Il serait injustifié d’attribuer ce retour à la seule mémoire enregistrée dans Mf.
- **Lent, écriture coupée.** Δ local / Δ avant vaut 15,24 % et 14,59 %. Le bilan signé de la zone donne respectivement −103,90 et −93,54 par le transport avec variation de densité, −42,82 et −42,76 par le lissage, +0,77 et +0,71 par l’oubli. Les autres termes nets sont nuls à l’arrondi. Les traces extérieures sont nécessaires au retour observé dans ce contrôle. Elles peuvent revenir par redistribution passive.
- **Deux inversions à conserver.** Écriture coupée, le canal rapide change de signe après dommage. Écriture active, le témoin intact lent change lui-même de signe. Ces cas ne satisfont pas une lecture de restauration du signe initial. Un écart important entre histoires peut aussi indiquer un nouveau codage.

## Le signal suit-il les cellules extérieures ou le reste du monde ?

Pour séparer ces effets, on conserve tous les champs autres que Mf de chaque histoire. Une seule fois, à l’extérieur des neuf cellules, on attribue au receveur les concentrations de mémoire de l’autre histoire, multipliées par sa propre densité. À l’intérieur, Mf reste nul. On vérifie l’horloge, l’absence de plancher actif, le domaine numérique, l’identité du receveur hors Mf et la reprojection sur soi. La variation de mémoire extensive est enregistrée. Ce contrôle artificiel n’est ni conservatif en Mf ni une greffe physique qualifiée. Un même milieu **initial** peut évoluer différemment ensuite.

A désigne gauche→droite, B l’inverse. Première lettre = fond physique receveur, seconde = origine de la mémoire extérieure. AA et BB correspondent aux branches locales ordinaires. AB et BA sont construites. Pour un même fond, changer la mémoire extérieure donne AA−AB ou BA−BB. La moyenne D de ces deux effets et la moyenne F des effets de fond à mémoire extérieure fixée vérifient D + F = AA−BB. Cette identité symétrique ne donne ni fraction d’information ni médiation causale unique. Les interactions et les effets simples figurent dans [le CSV](contrasts.csv).

| Monde | Canal | Écriture | AA−AB | BA−BB | D | F |
|---|---|---|---:|---:|---:|---:|
| 101 | rapide | active | −6,09 | −6,09 | −6,09 | +772,59 |
| 102 | rapide | active | −6,57 | −6,58 | −6,58 | +772,55 |
| 101 | rapide | coupée | −6,04 | −6,04 | −6,04 | −1,08 |
| 102 | rapide | coupée | −6,52 | −6,53 | −6,52 | −0,87 |
| 101 | lent | active | −96,70 | −96,74 | −96,72 | +999,84 |
| 102 | lent | active | −96,89 | −97,02 | −96,96 | +1 010,21 |
| 101 | lent | coupée | −96,64 | −96,68 | −96,66 | −49,28 |
| 102 | lent | coupée | −96,83 | −96,95 | −96,89 | −38,70 |

Sur le canal lent, l’origine de la mémoire extérieure infléchit la lecture dans le sens initial sur les deux fonds, même lorsque la réécriture finit par inverser le contraste total. Sur le canal rapide avec écriture, le fond physique domine.

**Limite de lecture.** Deux lectures appariées distinctes ne suffisent pas à reconnaître une histoire isolée. Par exemple, sur le canal rapide avec écriture après effacement local, A donne +1 066,43 dans le monde 101 et B donne +1 102,39 dans le monde 102. Les valeurs se chevauchent entre mondes. Il n’y a ici ni décodeur validé sur des mondes inédits, ni test d’une mémoire abstraite de l’ordre, ni preuve de réparation autonome.

## Vérification

- [Code](../../../research/mr01/) au commit `bef8d47ee16ae2606379e879ff6f6f16fcfc1ffd`. [Gel](../../../research/mr01/manifest.json) au commit `b8c9c839a4263997e0e35100cae84f1bb055e600`. [Données 101](73125101.json), [données 102](73125102.json), [inventaire](inventory.json), [durée](timing.json). Les quatre fichiers `*.json.gz` conservent les motifs, densités, scores et termes par étape. Le CSV recalcule les lectures à partir des motifs.
- Deux mondes déjà connus, 0 nouveau monde, 2/2 terminés, aucune perte de support dans la zone et aucun incident. 2 mondes × 2 histoires × 2 régimes × 5 bras × 16 pas = 640 transitions après intervention. Sham identique au témoin à chaque étape. Après déduplication du sham, 512 transitions et 32 états initiaux. Aucun recrutement supplémentaire.
- 44 tests ciblés, dont les 37 de MR00. Durée du pilote 23,95 s sous plafond de 120 s. Erreur maximale par cellule de 1,67 × 10⁻¹⁶ en concentration et 5,55 × 10⁻¹⁷ en quantité extensive. Relecture de chaque état et vérification des empreintes des bilans complets. La reproduction des mêmes histoires donne les mêmes 322 368 495 octets de `MR01-states.zip`. SHA-256 `7b8eef84587c992fed034da05dfd00da4f15d0e4c72b38c6450b44d81976d2dc`.
- Depuis la racine dans [l’environnement MR00](../../../research/mr00/README.md), utiliser un chemin de sortie neuf. L’audit reconstruit les deux histoires à partir des checkpoints MR00 et vérifie les états, résidus et lectures du ZIP. Les programmes de rapport réécrivent seulement le CSV et la figure dérivés.

```bash
python -m pytest -q research/mr00 research/mr01
python -m research.mr01.pilot bench /tmp/mr01-dev
python -m research.mr01.audit /tmp/mr01-dev --bench
python -m research.mr01.pilot pilot /tmp/mr01-replay
python -m research.mr01.audit /tmp/mr01-replay --compare results/memory-restoration-01/paired-01
python research/report_mr01.py
python research/plot_mr01.py
```

La commande suivante relit directement l’archive séparée fournie avec le lot.

```bash
python -m research.mr01.audit results/memory-restoration-01/paired-01 --archive /chemin/MR01-states.zip
```


## Analyse complémentaire après observation · d’où vient l’écriture ?

Ce calcul a été décidé après lecture du lot et porte uniquement sur les états déjà archivés. Pour ces paramètres, les coefficients d’expérience et d’absorption valent tous deux 1. À chaque pas, après consommation locale g, l’argument de tanh est donc

```text
(N avant consommation − g − c) + (g − moyenne_vivante(g))
= N avant consommation − c − moyenne_vivante(g).
```

La contribution explicite de g local s’annule à l’arrondi. La moyenne vivante inclut g, et les effets physiques de l’absorption sur les autres variables et sur les pas suivants subsistent.

Pour deux arguments a et b, on multiplie chacun des trois écarts signés entre histoires par la même pente sécante de tanh, avec sa dérivée si a = b. Leur somme restitue exactement la différence d’écriture à l’arrondi. Cette répartition symétrique porte sur le terme direct le long de la trajectoire observée. Elle ne mesure pas ce qui se passerait si on supprimait le nutriment.

| Monde | Effacement | Terme N | Terme −c | Écriture totale | Part signée de N |
|---|---|---:|---:|---:|---:|
| 101 | local | 1 079,22 | 3,82 | 1 083,04 | 99,65 % |
| 101 | total | 1 079,23 | 3,91 | 1 083,14 | 99,64 % |
| 102 | local | 1 078,14 | 3,84 | 1 081,98 | 99,64 % |
| 102 | total | 1 078,14 | 3,94 | 1 082,08 | 99,64 % |

Sommes des contrastes directs d’écriture sur 16 pas, en millionièmes d’unité de concentration. Le terme de moyenne vivante est inférieur en valeur absolue à 0,000001 dans cette unité dans chaque somme. Les deux canaux reçoivent le même terme direct, puis subissent des opérations différentes. **Environ 99,6 % concerne uniquement la différence d’écriture cumulée**, ni la mémoire totale ni la proportion de l’histoire récupérée. Le nutriment est déjà différencié avant le premier pas post-effacement. L’analyse vérifie les 64 contrastes pas par pas sur les deux canaux.

[Calcul](../../../research/write_sources_mr01.py) · [Détail numérique](write_sources.csv). Pour le reproduire sur l’archive originale ou celle du rejeu

```bash
python -m research.write_sources_mr01 /tmp/mr01-replay/MR01-states.zip
python -m pytest -q research/test_write_sources_mr01.py
```

**Prochaine expérience proposée.** À partir des mêmes états du pas 844, comparer l’effacement global avec et sans égalisation ponctuelle de N entre histoires. Définir à l’avance la transformation, sa conservation de masse à l’échelle de la paire, son sham et l’écart attendu au premier pas puis à +16. Aucun maintien forcé du champ. Ce test causal reste à faire.

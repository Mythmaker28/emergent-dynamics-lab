# MEMORY-RESTORATION-02 · que reste-t-il quand les nutriments sont les mêmes ?

**À +16 pas, il reste 0,385 à 0,417 % du contraste observé avec effacement seul.** L'écart entre les deux histoires se reforme dès le premier pas. Sa petite amplitude dépend de la réécriture. Quand celle-ci est coupée, les deux champs de mémoire restent exactement nuls sur la grille entière.

[Protocole gelé](../../../research/mr02/manifest.json) · [Données par pas](contrast.csv) · [Monde 101](73125101.json) · [Monde 102](73125102.json) · [Inventaire](inventory.json) · [Durée](timing.json)

![Contraste entre les histoires. La deuxième rangée agrandit la petite différence qui se reforme après égalisation.](contrast.png)

## Comparaison fixée avant les nouvelles observations

Nous avons repris les **deux mêmes mondes** de [MR01](../../memory-restoration-01/paired-01/README.md), graines 73125101 et 73125102. Le témoin et sa décomposition ultérieure étaient connus. Les trajectoires avec égalisation sur ces deux fonds ont été calculées après le gel. Aucun nouveau monde, aucun remplacement.

- À t = 800, la fenêtre fixe de 3 × 3 cellules est centrée sur le maximum de densité de chaque monde. LR reçoit 16 apports à gauche puis 16 à droite, RL l'inverse, à raison de 0,03 par cellule et par pas sur les trois cellules du côté choisi. Suivent quatre apports bilatéraux de 0,015 puis huit pas libres. Les doses imposées sont identiques au total. Ordre et récence restent liés.
- À t = 844, on met les deux champs extensifs de mémoire à zéro sur les 4 096 sites dans tous les cas. Le témoin conserve ses nutriments. Le sham calcule la moyenne puis rétablit les valeurs originales. Le traitement attribue aux deux histoires, **une seule fois et à chaque site**, la moyenne de leurs deux valeurs de N. La somme par site est conservée pour la paire. La quantité dans chaque histoire peut changer. Le reste de l'état est inchangé.
- Le moteur C1c reprend librement pendant 16 pas. L'écriture habituelle et l'écriture coupée forment deux comparaisons distinctes. Dans chaque canal, on calcule la concentration moyenne à droite moins celle à gauche, puis la différence Δ entre LR et RL. La fraction restante vaut Δ avec égalisation divisé par Δ du témoin au même pas. Elle a donc un autre dénominateur que le rapport à l'état avant effacement de MR01.

### Mesures avec écriture active

Les trois colonnes centrales sont en **millionièmes de concentration**. La variation signée vaut « égalisé moins témoin ». Au premier pas les deux canaux coïncident.

| Monde | Pas | Canal | Témoin | Égalisé | Variation | Part restante |
|---|---:|---|---:|---:|---:|---:|
| 101 | +1 | les deux | 117,032 | 0,252 | −116,779 | 0,2157 % |
| 102 | +1 | les deux | 117,000 | 0,245 | −116,754 | 0,2097 % |
| 101 | +16 | rapide | 773,752 | 3,201 | −770,551 | 0,4137 % |
| 102 | +16 | rapide | 773,482 | 3,222 | −770,260 | 0,4166 % |
| 101 | +16 | lent | 1 049,275 | 4,036 | −1 045,238 | 0,3847 % |
| 102 | +16 | lent | 1 049,033 | 4,050 | −1 044,983 | 0,3861 % |

La prédiction directionnelle 0 < Δ égalisé < Δ témoin tient aux deux échéances dans chaque canal de chacun des deux mondes. Ces lectures appariées partagent leurs états de départ. Avec écriture coupée les deux contrastes valent zéro à chaque pas et leur rapport est indéfini.

## D'où vient le petit écart ?

**Premier pas.** La différence maximale de N entre histoires passe de 0,044804 et 0,044844 à zéro. L'erreur maximale sur la somme par site est nulle. Le champ d'attraction c diffère encore dans la fenêtre, avec des écarts mesurés en racine de la moyenne des carrés de 7,41 × 10⁻⁵ et 8,43 × 10⁻⁵. Aux gains unitaires du moteur, l'absorption locale g se compense directement dans l'argument de l'écriture. Pour les sites vivants après effacement, le premier pas avec écriture active donne

```text
m₁ = m₂ = 0,0015 × tanh(N entrant − c entrant − moyenne de g sur les sites vivants)
```

La contribution différentielle directe de N est donc nulle à ce pas. Le terme de moyenne d'absorption contribue pour moins de 2 × 10⁻¹⁵ en valeur absolue au contraste. Le terme en c explique le reste à la précision du bilan. Un [calcul scalaire indépendant](../../../research/mr02/oracle.py) prédit l'absorption, sa moyenne et les deux concentrations sur la grille avant l'appel au moteur.

**Retour d'une différence de nutriments.** Les deux fonds physiques consomment différemment dès +1. Après diffusion et renouvellement, l'écart de N sur les 4 096 sites, mesuré par la racine de la moyenne des carrés, vaut 7,06 × 10⁻⁸ et 8,82 × 10⁻⁸ à +1, puis 5,78 × 10⁻⁷ et 7,13 × 10⁻⁷ à +16 avec écriture active. L'identité vérifiée à chaque pas utilise la différence de nutriments entrants moins la différence d'absorption, puis les opérations linéaires du moteur. L'égalisation initiale laisse cette réponse se produire.

**Bilan cumulé des 16 pas avec égalisation.** Même unité que ci-dessus. La pente de la sécante de tanh entre les deux histoires répartit le contraste direct d'écriture sur les trajectoires observées entre N, −c et la moyenne d'absorption prise avec son signe négatif. La dernière contribution est inférieure à 0,000001 dans cette unité. Les deux canaux reçoivent la même écriture.

| Monde | Terme en −c | Terme en N | Écriture totale | Part signée du terme en −c |
|---|---:|---:|---:|---:|
| 101 | 4,356505 | 0,036920 | 4,393425 | 99,16 % |
| 102 | 4,379335 | 0,044287 | 4,423622 | 99,00 % |

Ainsi, pour le canal rapide du monde 101, l'écriture de +4,393425 est réduite par l'oubli (−0,893285) et le transport (−0,312231). Les deux lissages ajoutent +0,012773. Les autres opérations ont une contribution nette inférieure à 10⁻¹² dans cette unité. On retrouve +3,200681 avant arrondis. Le [tableau complet](contrast.csv) conserve les deux scores, les écarts spatiaux, chaque terme cumulé et la décomposition de l'écriture dans les deux conditions. Les colonnes de concentration du CSV utilisent les unités natives. Les colonnes `writer_sum_*` décomposent `sum_write` et ne doivent pas être ajoutées une seconde fois.

## Portée

L'intervention sur N réduit de **99,58 à 99,62 %** le contraste observé après effacement seul à +16. Elle mesure l'effet de cette opération conjointe dans deux paires. Le chiffre de 99,00 à 99,16 % ci-dessus décrit la répartition comptable de l'écriture résiduelle. L'effet causal propre de c reste à tester. La densité et les champs internes peuvent influencer c et l'absorption ultérieure.

Les deux histoires peuvent toutes deux réécrire un motif important tout en restant très proches. Par exemple dans le monde 101 à +16, les lectures rapides égalisées valent +621,25 et +618,05. Leur différence de +3,20 ne mesure aucune fraction de souvenirs conservés. Une fenêtre fixe ne suit aucun individu. Ces deux cas ne démontrent ni décodage sur un monde inédit ni réparation autonome.

L'[étude antérieure, supplément S4](../../../paper/causal-persistence-ownership-01/SUPPLEMENT.md) mesurait l'absorption après une remise à niveau des nutriments et une phase d'attente. Ici, la carte commune reste spatialement structurée et la variable lue est le contraste de mémoire. Les deux lots et leurs effets restent séparés.

## Vérification et reprise

[Source](../../../research/mr02/) à `f7adbd5a865dbc4d3fff84a1a5ae34dc620a676d`, gel à `57495466247818a849e2e9a2ba60dd52f53a7125`, données à `2f799391fb6a2f06b983750886246503e03f2c57`. L'environnement exact et les empreintes des dépendances sont dans le manifeste. Le [rapport dérivé](../../../research/report_mr02.py) recalcule les lectures depuis les neuf concentrations et vérifie les sommes cumulées des bilans.

- 59 tests ciblés réussis, dont 14 nouveaux. Contrôle de développement sur 73125001 avant le lot. Pilote de 12,41 s sous plafond de 120 s et 250 Mo par exécution.
- 2/2 mondes terminés, aucune perte de support dans la fenêtre et aucun incident. 2 mondes × 2 histoires × 2 régimes × 3 interventions × 16 pas donnent 384 transitions observées. Sham identique au témoin à chaque étape, dédupliqué. Trajectoires avec et sans collecte identiques. Les 136 états témoins correspondent aux empreintes MR01, ainsi que les lectures et bilans.
- 272 états NPZ relus dont 256 transitions après déduplication. Erreurs absolues maximales de 4,34 × 10⁻¹⁹ sur la prédiction scalaire de mémoire à +1, 2,30 × 10⁻¹⁶ au plus sur le bilan des différences de N, 4,34 × 10⁻¹⁸ en concentration et 3,47 × 10⁻¹⁸ en quantité extensive. Tolérance inchangée `1e-12 + 1e-10 * abs(reference)`.
- Une reproduction à l'identique a donné les quatre mêmes séries compressées et les 144 329 193 mêmes octets de `MR02-states.zip`. SHA-256 `75a48012236b24fdbca29851b6ad7c69397d3d177e51129d055ff6f779bf6402`. Les fichiers `*.json.gz` conservent les motifs, densités, termes, empreintes des états et bilans à chaque pas. L'archive complète est régénérable depuis le dépôt.

Depuis la racine avec [l'environnement MR00](../../../research/mr00/README.md), employer des répertoires neufs.

```bash
python -m pytest -q research/mr00 research/mr01 research/test_write_sources_mr01.py research/mr02
python -m research.mr02.pilot bench /tmp/mr02-dev
python -m research.mr02.audit /tmp/mr02-dev --bench
python -m research.mr02.pilot pilot /tmp/mr02-replay
python -m research.mr02.audit /tmp/mr02-replay --compare results/memory-restoration-02/paired-01
sha256sum /tmp/mr02-replay/MR02-states.zip
python research/report_mr02.py
```

Pour relire directement les séries du dépôt avec l'archive séparée fournie, utiliser la commande suivante.

```bash
python -m research.mr02.audit results/memory-restoration-02/paired-01 --archive /chemin/MR02-states.zip
```

# MR06 · prédiction hors ajustement de deux nouveaux calendriers

Les deux rythmes construits après MR05 prédisent-ils deux contrastes issus de calendriers équilibrés de six blocs, sans réajustement ?

[Code source](../../../../research/mr06/holdout.py) · [Gel avant observations](../../../../research/mr06/manifest.json) · [Inventaire](inventory.json) · [Durée](timing.json)

## Protocole

Les six fonds de MR03 sont réutilisés. Aucun monde, paramètre ou mécanisme nouveau. Trois histoires reçoivent chacune six blocs unilatéraux de huit pas, trois à gauche et trois à droite, puis quatre pas bilatéraux et huit pas libres. Au pas 860, les deux mémoires sont conservées ou effacées globalement. Les modes d’écriture active et coupée, le sham et 16 pas libres sont enregistrés.

Les rythmes par monde et canal ont été calculés uniquement depuis MR05, puis inscrits dans le manifeste. Ils prédisent deux différences à +16 avec effacement global et écriture active.

- `middle` compare LLRRLR à LRLRLR. Les 36 derniers pas avant effacement sont identiques, dont 24 pas unilatéraux.
- `early` compare LRLRLR à RLLRLR. Les 44 derniers pas avant effacement sont identiques, dont 32 pas unilatéraux.

Chaque prédiction devait être positive et avoir une erreur relative inférieure ou égale à 1 %. Les 24 cas monde × canal × calendrier sont dépendants. Aucun résultat moyen ne remplace un cas.

## Résultat

Le signe est correct dans **24/24** cas. La précision passe dans **14/24** cas. Le critère quantitatif est donc en échec.

| Contraste | Amplitude observée | Erreur relative |
|---|---:|---:|
| `middle` | 62,71–85,05 millionièmes | 0,0053–1,3005 % |
| `early` | 42,03–56,70 millionièmes | 0,6307–2,3860 % |

En erreur signée `(observé − prédit) / prédit`, les 12 comparaisons `early`
sont positives, de +0,6307 à +2,3860 %. Les comparaisons `middle` vont de
−0,3412 à +1,3005 %. Neuf des dix échecs au seuil de 1 % se trouvent dans les
mondes 104–106 ; les mondes 101–103 passent 11 comparaisons sur 12. Cette
concentration est descriptive et n'identifie pas sa cause sur six fonds
réutilisés.

Les deux erreurs les plus faibles et les plus fortes ne sont pas choisies après coup. Les six CSV conservent les 1 632 lignes. Les JSON compressés conservent motifs, densités, termes et empreintes de chaque état. Les 1 152 transitions hors sham et 576 shams ont été rejoués exactement. Aucun site perdu, aucun monde remplacé. Durée 30,19 secondes, 660 433 octets avant le journal de durée.

## Interprétation bornée

Le modèle à deux rythmes saisit la direction et l’échelle approximative du souvenir des premiers blocs. Il ne prédit pas les nouveaux calendriers à la précision annoncée. Ce résultat affaiblit l’idée que trois résumés MR05 suffisent à décrire la réponse avec deux traces géométriques additives. Il ne démontre ni reconnaissance abstraite d’une séquence, ni nombre de réservoirs physiques, ni réparation autonome. Le modèle a été ajusté et testé sur les mêmes six fonds, avec un seul jeu de paramètres et une fenêtre alignée sur l’entrée.

## Commandes

```bash
python -m pytest -q research/mr06 research/test_verify_mr06.py research/test_report_mr06.py
python -I -S research/verify_mr06.py
python -m research.report_mr06
python -m research.mr06.holdout replay
```

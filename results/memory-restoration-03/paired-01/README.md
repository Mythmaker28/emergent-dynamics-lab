# MR03 · une différence de densité suffit-elle à réécrire un contraste ?

**Le contraste change deux fois de régime.** Après effacement global des deux mémoires et égalisation ponctuelle des cartes de nutriments N et d'attraction c, le contraste est sous le seuil numérique à +1, négatif à +2 puis positif à +16. La prédiction d'un contraste encore négatif à +16 échoue dans les six mondes et les deux canaux.

[Manifeste antérieur aux données](../../../research/mr03/manifest.json) · [Mesures à chaque pas](contrasts.csv) · [Inventaire](inventory.json) · [Coût](timing.json) · [Article V3 en préparation](../../../paper/memory-restoration-v3/README.md)

![Contrastes avec N puis N et c égalisés. Les lignes en pointillés désignent les deux anciens mondes.](contrast.png)

### Lecture du tableau

Chaque valeur est une différence LR moins RL de deux lectures droite moins gauche de la concentration moyenne par colonne dans la même fenêtre 3 × 3. Les nombres sont exprimés en millionièmes de concentration à +16 avec écriture normale. Les deux valeurs de chaque case correspondent aux canaux rapide puis lent. Chaque ligne représente un seul monde.

| Monde | Effacement seul | N égalisé | N et c égalisés | Densité différente, composition commune |
|---|---:|---:|---:|---:|
| 101 déjà vu | 773,75 / 1 049,27 | 3,201 / 4,036 | 0,4071 / 0,3642 | 0,4061 / 0,3629 |
| 102 déjà vu | 773,48 / 1 049,03 | 3,222 / 4,050 | 0,3709 / 0,3118 | 0,3708 / 0,3116 |
| 103 nouveau | 773,62 / 1 049,11 | 3,256 / 4,095 | 0,3878 / 0,3277 | 0,3895 / 0,3296 |
| 104 nouveau | 761,78 / 1 033,35 | 2,807 / 3,521 | 0,2946 / 0,2435 | 0,2955 / 0,2445 |
| 105 nouveau | 756,42 / 1 026,02 | 2,427 / 3,035 | 0,2171 / 0,1467 | 0,2172 / 0,1468 |
| 106 nouveau | 748,42 / 1 015,20 | 2,116 / 2,637 | 0,1838 / 0,1330 | 0,1827 / 0,1318 |

### Ce que montrent les contrôles

- Les deux premières graines viennent de MR00–02 et les quatre suivantes sont inédites. Les comparaisons portent sur les mêmes séquences de 44 pas que [MR02](../../memory-restoration-02/paired-01/README.md). À t = 844, on efface les deux mémoires sur toute la grille. On égalise éventuellement N et c à leur moyenne par site entre les deux histoires, une seule fois.
- À +16 dans les quatre nouveaux mondes, il reste 0,260 à 0,421 % du témoin après égalisation de N et 0,0131 à 0,0501 % après égalisation de N et c. Le résidu de la double égalisation représente 4,83 à 11,91 % de celui de N seul. Dans les deux mondes connus, ces trois intervalles sont 0,385 à 0,417 %, 0,0297 à 0,0526 % et 7,70 à 12,72 %. Ces étendues par canal et par monde ne mesurent aucune fraction d'information conservée.
- Dès +1, si c est égalisé, la différence de c vaut 0,02 fois la différence de densité entrante, cellule par cellule. Les deux canaux fraîchement écrits coïncident et le retour de leur différence dans la production de c est nul. L'absorption différenciée fait aussi diverger N. Le contraste local de mémoire à +1 est au plus 4,45 × 10⁻¹⁴ en unités natives sous double égalisation, avec un seuil fixé à 10⁻¹².
- Le contrôle `rho` met en commun les concentrations internes en pondérant par la densité. Il conserve les densités d'origine et les sommes extensives de la paire. Il reproduit le contraste final de `Nc` à moins de 0,90 % d'écart relatif sur les quatre nouveaux mondes. Dans `uv`, le transfert de la moitié de la différence de densité se fait à la composition du donneur, en atténuant la différence interne. Le plus grand contraste absolu à +16 y est inférieur à 0,00188 millionième. Le témoin `null` égalise aussi les quantités internes, et les états coïncident dès +1.
- Le CSV fournit aussi le traitement c seul et l'interaction signée Nc − N − c + base en unités natives. Les bras construits ne constituent pas une décomposition additive. Avec écriture coupée les deux champs restent exactement nuls. Les différences de densité suffisent dans la construction testée. L'unicité de cette voie et la réparation autonome restent ouvertes.
- Analyse descriptive après observation, le premier passage au positif après la phase négative se situe entre +10 et +14. Dans le monde 103, canal rapide, à +2 l'écriture cumulée apporte −0,0068 et le transport −0,0088 millionième. À +16 ces termes valent +0,7869 et −0,4241. L'oubli et le lissage ajoutent respectivement +0,0045 et +0,0206. Un seul instant donnerait une lecture incomplète du mécanisme.

### Preuves et rejeu

Source `88c8fb1d01b12a78469d7f2cd70cdd8062b0d5e6`, gel `df20ebc2e0e5b68a6f5c28fb1d6f99ab429b832d`, observations `03e0eb7db7a75f0d5babb07d9ddfb2d9d1be5abd`. Les 79 tests ciblés incluent 20 nouveaux contrôles. Les 6 mondes ont terminé en 76,74 s, sous les plafonds de 240 s et 32 Mo. Aucune exclusion ni perte de support. Le sham reproduit le témoin. Les trajectoires avec et sans observation coïncident. Les conditions de référence des deux premières graines correspondent à MR02.

6 mondes × 2 histoires × 2 régimes × 8 bras dont le sham × 16 pas donnent 3 072 transitions observées. Le rejeu a vérifié les 2 688 transitions hors sham, les empreintes des états complets et des bilans, les valeurs locales et les sommes des contributions. Les erreurs maximales sont de 5,21 × 10⁻¹⁸ au plus pour la concentration, 3,47 × 10⁻¹⁸ pour la quantité extensive et 3,11 × 10⁻¹⁶ au plus pour les deux bilans de champ. Critère inchangé, 10⁻¹² + 10⁻¹⁰ fois la valeur absolue de la référence.

Les fichiers `*.npz.gz` sont les checkpoints complets à t = 800. Les fichiers `*-on.json.gz` et `*-off.json.gz` contiennent les mesures par pas, les motifs, les empreintes et le détail des contributions. Les états intermédiaires sont reconstruits au rejeu. Depuis la racine dans [l'environnement documenté](../../../research/mr00/README.md), utiliser un chemin libre pour le contrôle court.

```bash
python -m pytest -q research/mr00 research/mr01 research/test_write_sources_mr01.py research/mr02 research/mr03
python -m research.mr03.pilot bench /tmp/mr03-dev
python -m research.mr03.audit /tmp/mr03-dev --bench
python -m research.mr03.audit results/memory-restoration-03/paired-01
python -m research.report_mr03
```

La commande d'audit régénère les six trajectoires du manifeste sans modifier les données. Pour reconstruire également les fichiers dans un nouveau dossier, exécuter `python -m research.mr03.pilot pilot /tmp/mr03-replay` puis `python -m research.mr03.audit /tmp/mr03-replay --compare results/memory-restoration-03/paired-01`.

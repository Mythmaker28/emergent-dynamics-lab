# Version 3.0 · dossier de relecture

**Relecture anglaise en cours, 26 pages.** La section 7 distingue les canaux et les dénominateurs. [MR04](../../results/memory-restoration-04/paired-01/README.md) montre comment un petit contraste intact peut masquer deux contributions opposées. La mise en ligne reste à la charge de l'auteur. Aucun DOI V3 n'a été attribué. Aucun changement de la version publiée.

[Manuscrit](manuscript/main.tex) · [Nouvelle section 7](manuscript/paired.tex) · [Résultats MR03](../../results/memory-restoration-03/paired-01/README.md) · [Métadonnées, changements et reproduction](RELEASE.md) · [Sources de la V2 publiée](https://doi.org/10.5281/zenodo.21948773)

La nouvelle section étudie le retour d'un contraste entre deux histoires après effacement global. L'avantage local reste indéterminé dans l'étude antérieure. Le test supplémentaire sur six fonds physiques, dont quatre nouveaux, ne modifie aucun verdict historique. La prédiction d'un contraste négatif à +16 échoue dans les six mondes. Le contrôle de densité reproduit le faible résidu dans les conditions étudiées.

## Dernier point de reprise · MR06, 04:25 Paris

**1/10 passages planifiés consommé.** [MR06](../../results/memory-restoration-06/paired-01/README.md) a testé sans réajustement le contre-exemple à deux taux construit après MR05. Source `475b3510`, gel annoncé puis commité à `45cc6f3c`, données et lecteur indépendant `a300402b`. Les 24/24 contrastes ont le signe prédit, mais seulement 14/24 respectent la tolérance gelée de 1 %. Le résumé échoue donc quantitativement. Aucun monde nouveau, aucune physique modifiée.

Le manuscrit anglais compte 27 pages. L'archive de relecture 05 contient 235 fichiers, pèse 10 722 479 octets et porte le SHA-256 `a5f796301240c6c4c76c8941c8146713214e6bf70a9dc5925cc065900b381e6f`. Après extraction, les 234 empreintes listées et 149 tests ont passé. Reprendre les modules et résultats jusqu'à MR06 inclus. Prochaine action, intégrer le premier calcul indépendant de Claude disponible puis auditer la continuité textuelle avec la V2 déposée. Ne pas lancer un nouveau monde ni convertir l'échec de précision en preuve de reconnaissance de séquence. La V3 reste sous 90/100 et demeure le chantier actif.

## Chaîne de vérification

- Branche `research/memory-restoration-00-20261215`, [PR43](https://github.com/Mythmaker28/emergent-dynamics-lab/pull/43) en brouillon sur PR35. Référence historique C1c à `298b670d`. Source MR03 `88c8fb1d`, gel `df20ebc2`, observations `03e0eb7d`, rapport `0f502128`, édition initiale `50471d29`.
- Les commandes de [RELEASE.md](RELEASE.md) ont été contrôlées sur la copie de travail et les données extraites. Pour une nouvelle archive, après compilation, lancer à la racine `python paper/memory-restoration-v3/package.py /tmp/nom-libre.zip`. Le script refuse tout écrasement. L'archive est le support de référence pour les empreintes des fichiers. Les PDF distribués séparément peuvent porter des métadonnées supplémentaires.
- L'archive initiale de 164 fichiers inclut les sources LaTeX, le PDF anglais de 24 pages, les figures, le code C1c nécessaire, les tests, les protocoles et les données des quatre expériences. SHA-256 du ZIP initial `4e0edaaa96699f83ddfe0ecfab87b6bf48a22d51bfa8c1722956d7b8e98a2780`. Sur extraction neuve, toutes les empreintes concordent avant et après le rejeu, la reconstruction du CSV, de la figure et du tableau. 79 tests réussis, 2 688 transitions hors sham vérifiées.
- L'archive d'auteur d'août diffère du dépôt Zenodo V2. La première page déposée insiste sur le codage analytique du support des interventions. La qualification est explicite dans la version de travail. Comparaison rédactionnelle complète, déclarations, éventuelles corrections et licence du nouveau matériel restent à examiner.

## Reprises numérotées

**0 sur 10 au 15 décembre à 02:52 Paris.** Le travail interactif a déjà couvert D1–D3, la lecture indépendante des 408 lignes et 72 cases, M1, M2, X3b et le test O1 de Claude. [Fichier commun de coordination](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/claude/xcheck-paper-20261215/docs/coordination/NUIT_2026_12_15.md) et commentaires PR43 à relire à chaque passage. Claude tient la PR44, ChatGPT la PR43. Les dix passages programmés sont bornés de 03:07 à 12:07, heure de Paris. Vérifier la situation réelle à chaque reprise et le verrou AGENTS. Ne pas répéter le lot MR04 comme une nouvelle étude.

- MR04, code `1e2de0d7`, gel `7bce2267`, observations `d9bbd7ac`, intégration `6732e394`, précision X3b au commit de ce fichier. 0 monde nouveau, 4 réutilisés, 8/8 lectures sous le seuil. 512 transitions hors sham, 256 shams. Le test AVX-512 de Claude porte sur MR02 et MR03 seulement.
- Archive de relecture 03, 189 fichiers, SHA-256 `43b4747d54d41996e1ba20eb54ec2b1805da80bd2924807446482fd26d0a8fac`. 119 tests réussis après extraction, relecture décimale, rejeu MR04 et empreintes vérifiées. Sources et instructions du paquet dans [RELEASE.md](RELEASE.md).
- Prochaine action, construire un contre-exemple distinguant récence du dernier côté stimulé et ordre des phases. Avant une éventuelle robustesse, annoncer le gel sur PR43. Conserver les six graines existantes. Pas de nouvelle physique, campagne historique, publication ou fusion. Comparaison avec le PDF V2 déposé encore partielle. Ne pas confondre la source d’août avec le fichier publié.
- Pour toute extraction ciblée, vérifier le SHA de la branche et les octets. Conserver les modules research/mr00 à mr04, research/*mr0*, les résultats correspondants, la capsule PR35 avec son manifeste et la V3. Le verrou est dans edlab/runtime_lock.py.


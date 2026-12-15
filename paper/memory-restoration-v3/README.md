# Version 3.0 · dossier de relecture

**État initial avant les sept reprises.** La première version anglaise a été compilée et relue visuellement. La mise en ligne reste à la charge de l'auteur. Aucun DOI V3 n'a été attribué. Aucun changement de la version publiée.

[Manuscrit](manuscript/main.tex) · [Nouvelle section 7](manuscript/paired.tex) · [Résultats MR03](../../results/memory-restoration-03/paired-01/README.md) · [Métadonnées, changements et reproduction](RELEASE.md) · [Sources de la V2 publiée](https://doi.org/10.5281/zenodo.21948773)

La nouvelle section étudie le retour d'un contraste entre deux histoires après effacement global. L'avantage local reste indéterminé dans l'étude antérieure. Le test supplémentaire sur six fonds physiques, dont quatre nouveaux, ne modifie aucun verdict historique. La prédiction d'un contraste négatif à +16 échoue dans les six mondes. Le contrôle de densité reproduit le faible résidu dans les conditions étudiées.

## Chaîne de vérification

- Branche `research/memory-restoration-00-20261215`, [PR43](https://github.com/Mythmaker28/emergent-dynamics-lab/pull/43) en brouillon sur PR35. Référence historique C1c à `298b670d`. Source MR03 `88c8fb1d`, gel `df20ebc2`, observations `03e0eb7d`, rapport `0f502128`, édition initiale `50471d29`.
- Les commandes de [RELEASE.md](RELEASE.md) ont été contrôlées sur la copie de travail et les données extraites. Pour une nouvelle archive, après compilation, lancer à la racine `python paper/memory-restoration-v3/package.py /tmp/nom-libre.zip`. Le script refuse tout écrasement. L'archive est le support de référence pour les empreintes des fichiers. Les PDF distribués séparément peuvent porter des métadonnées supplémentaires.
- L'archive initiale de 164 fichiers inclut les sources LaTeX, le PDF anglais de 24 pages, les figures, le code C1c nécessaire, les tests, les protocoles et les données des quatre expériences. SHA-256 du ZIP initial `4e0edaaa96699f83ddfe0ecfab87b6bf48a22d51bfa8c1722956d7b8e98a2780`. Sur extraction neuve, toutes les empreintes concordent avant et après le rejeu, la reconstruction du CSV, de la figure et du tableau. 79 tests réussis, 2 688 transitions hors sham vérifiées.
- L'archive d'auteur d'août diffère du dépôt Zenodo V2. La première page déposée insiste sur le codage analytique du support des interventions. La qualification est explicite dans la version de travail. Comparaison rédactionnelle complète, déclarations, éventuelles corrections et licence du nouveau matériel restent à examiner.

## Reprises numérotées

**0 sur 7** au dépôt initial. À chaque reprise, ajouter le numéro, la preuve et l'action suivante. La première vérification indépendante doit recalculer la lecture signée, l'effet de la double égalisation et les résultats des contrôles de densité depuis les motifs bruts. Poursuivre par les contre-exemples, une robustesse bornée si qualifiée, la critique scientifique, l'édition, le contrôle du paquet et la livraison finale. Respecter AGENTS et le verrou de chaque exécution planifiée. Conserver les mêmes six mondes. Aucune campagne historique, publication ou fusion.

En cas d'extraction ciblée, vérifier la branche réelle par SHA et conserver les chemins relatifs. Le module de verrouillage du dépôt est `edlab/runtime_lock.py`. Le code et les données des tests sont sous `research/mr00` à `research/mr03`, les modules `research/*mr0*.py`, `results/memory-restoration-*` et la capsule `paper/causal-persistence-ownership-01` avec son manifeste. Ne jamais substituer le moteur d'une autre branche.

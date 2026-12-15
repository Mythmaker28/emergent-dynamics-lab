# Version 3.0 · dossier de relecture

## Clôture · passage 7/10, 15 décembre 2026

[Passation finale en français](FINAL_HANDOFF_FR.md) · [Preuves machine lisibles](FINAL_DELIVERY.json). Archive 10 récupérée depuis la copie privée et revérifiée (251/251 empreintes et blobs Git ; 165/165 tests en 17,07 s ; quatre audits). Le PDF et les sources sont inchangés. Claude a clôturé à `907dc39effd43251292e181c1e47cb247ad702ce`; son lecteur X5 repris ici confirme 8/8 commits et 115/115 nombres sur le vrai manuscrit (le JSON ancien conserve les 3/8 du précédent état). Note indépendante 79/100. **Aucune V4, dépôt ou fusion.** Fin anticipée des passages : seule action suivante, relecture/responsabilité de Tommy et licence des nouveaux scripts/données avant reconstruction de fichiers autorisables au dépôt. Aucun automatisme modifié.


**Relecture anglaise en cours, 28 pages.** La section 7 distingue les canaux et les dénominateurs. [MR04](../../results/memory-restoration-04/paired-01/README.md) montre comment un petit contraste intact peut masquer deux contributions opposées. La mise en ligne reste à la charge de l'auteur. Aucun DOI V3 n'a été attribué. Aucun changement de la version publiée.

[Manuscrit](manuscript/main.tex) · [Nouvelle section 7](manuscript/paired.tex) · [Audit V2–V3](V2_TO_V3_AUDIT.json) · [Source V2 déposée pour audit](provenance/v2-deposited/README.md) · [Audit affirmations–sources](CLAIM_AUDIT.json) · [Audit de livraison](RELEASE_AUDIT.json) · [Audit de l'archive](ARCHIVE_AUDIT.json) · [Métadonnées Zenodo candidates](ZENODO_METADATA.json) · [Carte de licences](LICENSE_OR_LICENSE_MAP.md) · [Résultats MR03](../../results/memory-restoration-03/paired-01/README.md) · [Changements et reproduction](RELEASE.md)

La nouvelle section étudie le retour d'un contraste entre deux histoires après effacement global. L'avantage local reste indéterminé dans l'étude antérieure. Le test supplémentaire sur six fonds physiques, dont quatre nouveaux, ne modifie aucun verdict historique. La prédiction d'un contraste négatif à +16 échoue dans les six mondes. Le contrôle de densité reproduit le faible résidu dans les conditions étudiées.

## Dernier point de reprise · archive déterministe et extraction autonome, 08:18 Paris

**6/10 passages planifiés consommés.** Les deux noms candidats au dépôt sont
stables (`Lepesteur_Causal_Persistence_V3.pdf` et
`Lepesteur_Causal_Persistence_V3_Source_Data.zip`). Le nouvel audit standard
library vérifie l'ordre et l'unicité des entrées ZIP, les chemins relatifs, les
dates fixes, la compression, l'absence de caches, l'exhaustivité des empreintes,
le PDF, la source V2 exacte et le plafond de 250 Mo. Deux constructions dans le
même environnement sont identiques octet par octet ; des témoins corrompus avec
traversée de chemin ou fausse empreinte échouent comme prévu.

La première extraction a utilement échoué sur 1/164 tests : le reconstructeur
cherchait le PDF dans le dossier de compilation absent du ZIP. Le correctif
utilise le PDF final à la racine en secours et possède son propre test. Après
reconstruction et nouvelle extraction, **165/165 tests**, les **251 empreintes**
et les quatre audits passent. Après intégration de la deuxième relecture
indépendante de Claude au commit
[`e90910c4`](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/e90910c4801d639753d19f13213a33754593564d/research/xcheck/X5_V2_V3_CONTINUITY.md),
les cinq commits historiques omis, les deux registres V2, le hors-champ complet
et le rôle du contrôleur ont été restaurés ou précisés. Son lecteur retrouve
115/115 nombres V2 et les réserves centrales ; aucun désaccord numérique.
L'audit interne couvre maintenant 20 frontières. La responsabilité finale de
l'auteur reste volontairement en attente et bloque le dépôt. Note indépendante :
**79/100**. Archive 10 finale : **252 fichiers**, **10 228 880
octets**, SHA-256
`e30b5d8c22c9e692af5304bc1296f866ba9b9927653fc2a72ab8b71d36255d4e`.
PDF final optimisé : 28 pages, 922 171 octets, SHA-256 `76e65546...`.
Aucun monde,
paramètre, mécanisme ou résultat scientifique nouveau. Prochaine action exacte :
résoudre la licence de réutilisation du code, puis obtenir la relecture et la
prise de responsabilité explicites de Tommy avant toute candidate de dépôt.

## Point précédent · provenance et livraison autonomes, 07:22 Paris

**5/10 passages planifiés consommés.** Le TeX exact de la V2 déposée est
maintenant inclus comme entrée d'audit isolée, avec sa carte de licence et un
registre de provenance. Son SHA-256 `1ef9e8be...` est inchangé ; PR35 reste une
lignée de provenance du moteur distincte. L'audit V2--V3 est donc exécutable
sans téléchargement externe. `ZENODO_METADATA.json` ne contient que les trois
DOI connus (V2, V1 et concept), n'autorise aucun dépôt et ne fabrique pas de DOI
V3. `RELEASE_AUDIT.json` passe avec deux blocages déclarés : approbation finale
de Tommy non enregistrée et absence de licence de réutilisation explicite pour
le code récent inclus. Le manuscrit signale désormais ce dernier point.

Archive de relecture 09 : 250 fichiers, 10 777 199 octets, SHA-256
`942c6d774296b8ac2a59c1e90155e9860233b7efc67a85aecf4fe0f030be53c8`.
Après extraction neuve, les 249 empreintes, les audits de continuité,
d'affirmations et de livraison, les sept figures et 161 tests passent. PDF :
28 pages, 1 513 300 octets, SHA-256
`b265e7668d13b8594d2c991290677932e272228f20717ea356edec8b0925f3fe`.
Aucun monde, paramètre ou mécanisme nouveau. Prochaine action exacte : intégrer
l'audit V2--V3 indépendant de Claude s'il est disponible, puis résoudre ou
borner explicitement la licence du code avant toute candidate de dépôt.

## Point précédent · arbitrage MR06 indépendant, 06:20 Paris

**4/10 passages planifiés consommés.** Le rapport indépendant de Claude au
commit [`f172a886`](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/f172a88601e1a91723b07048f6dc78023e87f3e7/research/xcheck/REVIEW_MR05_MR06.md)
a été recalculé depuis les CSV engagés, sans utiliser son lecteur. Les valeurs
concordent : les 12 erreurs signées du contraste ancien sont positives
(+0,6307 à +2,3860 %), le contraste intermédiaire va de -0,3412 à +1,3005 %,
et 9 des 10 échecs au seuil de 1 % se trouvent dans les mondes 104--106. Cette
concentration est décrite sans explication causale. Le manuscrit précise aussi
que les deux taux de MR05 sont exactement identifiés par deux résumés ; MR06
est leur premier test hors ajustement. L'audit autonome couvre désormais 29
affirmations et deux tests adversariaux. MR05 et MR06 ont été rejoués
exactement. Prochaine action exacte : vérifier les identifiants, licences,
liens et métadonnées de dépôt, puis intégrer le prochain retour indépendant.

Archive de relecture 08 : 241 fichiers, 10 741 420 octets, SHA-256
`77bd970b9ce4da78444ece722fc419648e1842620fcdf4ee8e7a079836593827`.
Après extraction neuve, les 240 empreintes, les 29 affirmations, les sept
figures et 156 tests passent. PDF : 28 pages, 1 512 753 octets. Aucun monde,
paramètre ou mécanisme nouveau.

## Point précédent · audit affirmations–sources, 05:20 Paris

**3/10 passages planifiés consommés.**
`research/audit_v3_claims.py` recalcule désormais 24 affirmations de la V3
depuis les CSV engagés de MR01--MR06 sans importer les modules MR. Il vérifie
aussi les sept PNG effectivement inclus. Le fichier `CLAIM_AUDIT.json` passe ;
un test adversarial prouve qu'un nombre modifié dans le manuscrit est détecté.
L'ancien `fig3_committed_spatial_states.png` reste dans le paquet pour la
continuité V2 mais n'est pas cité, conformément à la limite sur l'absence
d'état spatial primaire 03G engagé. Prochaine action exacte : intégrer le
prochain rapport indépendant de Claude, puis rejouer la barrière complète
d'extraction avant la candidate finale.

Archive de relecture 07 : 241 fichiers, 10 739 095 octets, SHA-256
`5234120ca5c707036fa4c25823570a9924fa822cf4e43869db3ddd73d79d62fe`.
Après extraction neuve, les 240 empreintes listées, l'audit de 24 affirmations,
les sept figures et 155 tests passent. PDF : 28 pages, 1 511 574 octets.

## Point précédent · continuité V2–V3, 05:15 Paris

**2/10 passages planifiés consommés.** L'archive officielle de la V2 déposée a été téléchargée depuis Zenodo. Son MD5 `8a547eb521cfa470590eaf484523bf75` correspond au registre et toutes ses empreintes internes passent. Le source TeX déposé porte le SHA-256 `1ef9e8be51eac3908ad2025bafa7cda466441c443c3d5ddb2c52f487cc5ff148`.

L'audit a détecté puis corrigé cinq régressions du brouillon issu de la source d'août, notamment l'affaiblissement de la sélection post-histoire, la disparition du caractère conditionnel du mapping d'identifiabilité et l'omission de Feng et al. Le contrôle automatisé passe sur dix frontières de revendication, six groupes numériques et deux formulations interdites. Le manuscrit compte 28 pages. L'archive de relecture 06 contient 238 fichiers, pèse 10 731 833 octets et porte le SHA-256 `fe4cbba4d34cb97cf8591d48afb0d3e10ef6b574d577df59f4517d589f46c263`. Après extraction, toutes les empreintes et 153 tests passent. Prochaine action, intégrer le premier nouveau retour de Claude et effectuer un audit visuel ciblé du PDF. Aucun nouveau monde ni changement de physique.

## Chaîne de vérification

- Branche `research/memory-restoration-00-20261215`, [PR43](https://github.com/Mythmaker28/emergent-dynamics-lab/pull/43) en brouillon sur PR35. Référence historique C1c à `298b670d`. Source MR03 `88c8fb1d`, gel `df20ebc2`, observations `03e0eb7d`, rapport `0f502128`, édition initiale `50471d29`.
- Les commandes de [RELEASE.md](RELEASE.md) ont été contrôlées sur la copie de travail et les données extraites. Pour une nouvelle archive, après compilation, lancer à la racine `python paper/memory-restoration-v3/package.py /tmp/nom-libre.zip`. Le script refuse tout écrasement. L'archive est le support de référence pour les empreintes des fichiers. Les PDF distribués séparément peuvent porter des métadonnées supplémentaires.
- L'archive initiale de 164 fichiers inclut les sources LaTeX, le PDF anglais de 24 pages, les figures, le code C1c nécessaire, les tests, les protocoles et les données des quatre expériences. SHA-256 du ZIP initial `4e0edaaa96699f83ddfe0ecfab87b6bf48a22d51bfa8c1722956d7b8e98a2780`. Sur extraction neuve, toutes les empreintes concordent avant et après le rejeu, la reconstruction du CSV, de la figure et du tableau. 79 tests réussis, 2 688 transitions hors sham vérifiées.
- La source déposée V2 est désormais vérifiée directement, avec audit machine lisible. Les frontières historiques essentielles, les groupes numériques et le caractère conditionnel de l'analyse de rang sont conservés. Les déclarations, la licence du nouveau matériel et l'approbation finale de Tommy restent à examiner.

## Reprises numérotées

**0 sur 10 au 15 décembre à 02:52 Paris.** Le travail interactif a déjà couvert D1–D3, la lecture indépendante des 408 lignes et 72 cases, M1, M2, X3b et le test O1 de Claude. [Fichier commun de coordination](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/claude/xcheck-paper-20261215/docs/coordination/NUIT_2026_12_15.md) et commentaires PR43 à relire à chaque passage. Claude tient la PR44, ChatGPT la PR43. Les dix passages programmés sont bornés de 03:07 à 12:07, heure de Paris. Vérifier la situation réelle à chaque reprise et le verrou AGENTS. Ne pas répéter le lot MR04 comme une nouvelle étude.

- MR04, code `1e2de0d7`, gel `7bce2267`, observations `d9bbd7ac`, intégration `6732e394`, précision X3b au commit de ce fichier. 0 monde nouveau, 4 réutilisés, 8/8 lectures sous le seuil. 512 transitions hors sham, 256 shams. Le test AVX-512 de Claude porte sur MR02 et MR03 seulement.
- Archive de relecture 03, 189 fichiers, SHA-256 `43b4747d54d41996e1ba20eb54ec2b1805da80bd2924807446482fd26d0a8fac`. 119 tests réussis après extraction, relecture décimale, rejeu MR04 et empreintes vérifiées. Sources et instructions du paquet dans [RELEASE.md](RELEASE.md).
- Prochaine action, construire un contre-exemple distinguant récence du dernier côté stimulé et ordre des phases. Avant une éventuelle robustesse, annoncer le gel sur PR43. Conserver les six graines existantes. Pas de nouvelle physique, campagne historique, publication ou fusion. Comparaison avec le PDF V2 déposé encore partielle. Ne pas confondre la source d’août avec le fichier publié.
- Pour toute extraction ciblée, vérifier le SHA de la branche et les octets. Conserver les modules research/mr00 à mr04, research/*mr0*, les résultats correspondants, la capsule PR35 avec son manifeste et la V3. Le verrou est dans edlab/runtime_lock.py.


# RUN-20261215-ELL-RESUME — reprise documentaire et conception

## Identité, mandat et temps

Rôle : ChatGPT, agent principal /root, intégration de trois lectures spécialisées.
Run ID : RUN-20261215-ELL-RESUME.
Date du dossier : 15 décembre 2026, Europe/Paris ; les lectures ont commencé le 14 décembre en UTC.
L'heure exacte du premier outil n'a pas été échantillonnée. Premier relevé explicite de l'horloge par l'intégrateur : 23:28:06 UTC, après les premières lectures. L'heure de publication est celle du commit Git contenant ce journal.

Le propriétaire a demandé de vérifier l'accès à son GitHub, de faire le bilan de l'endroit où il avait laissé Emergent Life Lab, et a proposé d'y ajouter une expérience ou d'y travailler directement. Le périmètre retenu est un bilan daté et un protocole concret de restauration de mémoire, dans une nouvelle proposition de modification. Une campagne de mondes n'était pas nécessaire à ce livrable.

## État Git

Début : dépôt distant `Mythmaker28/emergent-dynamics-lab`, main `3e0e13b71c976d6dcf9602310084c908b8885541`, arbre `e58b7f520bd2bb9aaf801367e07cf081f5807e47`.

Les lectures et écritures passent par le connecteur GitHub. Les fichiers de travail locaux sont une extraction documentaire ciblée, pas un clone intégral ni une nouvelle reconstruction des données. La nouvelle arborescence part de l'arbre Git complet de main et ne remplace que les chemins déclarés.

Fin : branche `research/memory-restoration-design-20261215`, commit contenant ce journal ; main et toutes les branches/PR historiques restent inchangés par cette intervention. La nouvelle PR est un brouillon visant main. La vérification finale porte sur les refs, la liste des fichiers modifiés et le contenu retourné par GitHub.

## Lectures et actions

- Métadonnées du dépôt, historique récent de main, deux pages de branches, huit PR ouvertes et quatre PR récentes fusionnées.
- README, puis AGENTS et contexte requis : RESEARCH_CHARTER, PROJECT_STATE, DECISION_LOG, EXPERIMENT_INDEX, RUN_INDEX, dernier journal de main, manifeste et rapport du pilote Route E.
- Les longs historiques ont été récupérés puis inspectés par sections ciblées, titres et fins. Aucune lecture exhaustive de toutes les décisions et de toutes les branches n'est revendiquée.
- ROADMAP, rapport/décision/manifeste du pilote et journal du 28 octobre au SHA exact de main.
- PR35 au SHA 298b670d : synthèse française et supplément (notamment S2.3). Lecture spécialisée du manuscrit, de la matrice de claims et des anciennes interventions.
- PR33 au SHA cff7f263 : NEXT_SCIENTIFIC_ROUTES_01R.
- PR39–41 : descriptions et métadonnées ; le réviseur CI a lu patches, checks exacts et deux logs primary-repro.
- Rédaction de REPRISE_2026_12_15.md et MEMORY_RESTORATION_00_PROTOCOL.md ; ajout daté de navigation dans PROJECT_STATE et lignes dans les deux index.
- Relecture scientifique indépendante du protocole : précisions sur plancher/projection, maintien des pertes de support dans l'inventaire et calcul des termes additifs depuis le même état.
- Publication documentaire par nouveaux objets Git et nouvelle branche ; aucune fusion d'une PR antérieure.

## Fichiers importants

Nouveaux : bilan de reprise, protocole MEMORY-RESTORATION-00, ce journal et trois journaux spécialisés.
Modifiés : docs/PROJECT_STATE.md (addendum daté), docs/EXPERIMENT_INDEX.md (proposition non exécutée), docs/RUN_INDEX.md (quatre entrées).
Aucun fichier de moteur, donnée, test Python, workflow, seuil, verrou ou configuration n'est modifié.

Les comptes rendus détaillés intermédiaires des réviseurs ont servi au bilan ; ils ne sont pas eux-mêmes ajoutés comme de nouvelles preuves expérimentales.

## Vérification

Relecture de la proposition, vérification des insertions et de la préservation des contenus historiques, inspection de la portée des chemins avant publication, puis comparaison GitHub de la branche et de main. Les ajouts sont uniquement Markdown. Aucune suite pytest n'a été exécutée pour ce changement documentaire.

Commandes locales de lecture : `rg --files` et scripts Python de lecture/contrôle de fichiers. Les requêtes distantes sont les lectures GitHub documentées par les réviseurs, puis création d'un arbre basé sur main, commit, branche et draft PR. Aucun workflow n'est déclenché manuellement ; les déclencheurs GitHub ordinaires peuvent s'appliquer à la publication.

## OBSERVED

- main est daté du 28 octobre ; le dernier push visible avant notre intervention date du 7 novembre.
- Huit PR étaient ouvertes ; #34 et #35 ne ciblent pas main.
- Le pilote Route E rapporte 48/48 inéligibles et deux risques de conception ; aucune confirmation positive/négative du phénomène n'en découle.
- PR35 rapporte l'effet causal borné de mémoire construite dans 21/50 mondes admissibles, avec réduction relative descriptive de 5,57 % ; avantage local non établi.
- Les termes de copie/lissage/écriture sont explicites ; aucun mécanisme de réparation autonome distinct n'est établi dans le manuscrit.
- La CI des têtes #39–41 est verte, mais ne couvre pas toute la suite pytest ; huit échecs restent documentés historiquement.
- La documentation de navigation est partiellement ancienne et répartie entre branches.

## INFERRED

Le principal besoin de reprise est de relier résultats, limites et états de branches. Ajouter une grande simulation sans nouvel instrument d'attribution ne répondrait pas à la question de restauration active.

## HYPOTHESIS

Un bilan discret passif et des clones qualifiés peuvent rendre attribuable une reconstruction régionale apparente. Cette hypothèse d'instrumentation n'est pas testée par le présent travail.

## WHAT WOULD FALSIFY THIS?

Une reprise non identique, un sham non neutre ou un bilan qui ne reconstruit pas les sous-étapes invalideraient l'instrument proposé. Un artefact scientifiquement qualifié non inspecté qui établit déjà une restauration autonome modifierait le bilan du projet. Une modification ultérieure des refs ou checks rendrait ce snapshot daté à actualiser.

## Échecs et limites

Un essai d'endpoint README effectué dans le contexte précédent avait été rejeté ; les lectures de fichiers par chemin ont fonctionné. Les premières sorties de métadonnées étaient trop volumineuses : elles ont été conservées en mémoire d'outil puis résumées. Aucun de ces incidents ne change les résultats scientifiques.

Pas de reproduction indépendante de trajectoires, de réanalyse statistique, de calcul énergétique, de revue exhaustive de littérature ou de certificat de nouveauté. La proposition n'est pas une préenregistration achevée ; checkpoints, horizon et conventions doivent encore être qualifiés et gelés.

## Décisions et handoff

MEMORY-RESTORATION-00 est enregistré comme DRAFT_DESIGN_NOT_RUN. Les comparaisons mémoire/renouvellement/identité restent séparées. La réparation locale peut utiliser de la redondance ; aucun gain global d'information n'est exigé.

Prochaine tâche technique de cette piste : instrumentation passive et qualification de clonage/sham sur preuves synthétiques ou de développement, avant un pilote scientifique. Les états historiques Route E sont conservés sans les déclarer résolus.

Exécution active de cette reprise : aucune. Verrou : non applicable à cette intervention interactive sur une branche nouvelle ; aucun verrou d'un autre agent n'a été lu, supprimé ou remplacé.


# Journal de revue scientifique indépendante

- **Rôle :** sous-agent `/root/substrate_critique`, revue scientifique documentaire.
- **Run ID :** `REVIEW-20261215-SCIENCE`.
- **Périmètre :** audit en lecture seule du dépôt `Mythmaker28/emergent-dynamics-lab`, état des preuves, limites des affirmations, tests déjà proposés ou arrêtés.
- **Temps :** début non horodaté ; audit effectué pendant la session précédant cette rédaction. Rédaction vers 00 h 29, le 15 décembre 2026, heure de Paris. L'horloge consultée a renvoyé `2026-12-14 23:29:08 UTC` ; aucune heure précise de début n'est reconstruite.
- **Mandat :** lecture seule du dépôt distant ; création locale de ce journal et du compte rendu expressément demandée ensuite par l'agent principal.

## État Git au début et à la fin

Aucun checkout local n'a été créé ou modifié par ce sous-agent ; aucun HEAD local n'est revendiqué.
Le connecteur GitHub a fourni les fichiers et métadonnées. Aucune commande de mutation distante, aucun commit, push, commentaire, merge ou publication n'a été exécuté.
Les refs distantes observées sont consignées ci-dessous. Elles n'ont pas fait l'objet d'une nouvelle vérification finale ; aucune stabilité face à des modifications d'autres acteurs n'est supposée.

| Périmètre | Ref observée |
|---|---|
| PR #35, `astra/edl-flagship-audit-01` | `298b670d961e4915753e2cfcba0b96738af63284` |
| Base PR #35, `recovery/astra-edl-tbrt02-20260905` | `2422492d13fa5e333d4d3111e9ca95de2d7cc9b7` |
| PR #33, `audit/chatgpt-independent-red-team-roadmap-01r` | `cff7f263c6acb65f94c18d50f71ab57658e12b80` |
| PR #34, `astra/ising-life-manuscript-v2-final-seal-01` | `22ce04d50f2b3ab25b39cbdc1ec5c3c89570e3c6` |
| PR #41, `auto/primary-repro-ci` | `dfd5fdc830c23fc2acc25a67dd2a503fc2e5a2d8` |
| `main`, tel que rapporté comme base de la PR #41 | `3e0e13b71c976d6dcf9602310084c908b8885541` |

Les fichiers ordinaires de `main` ont été lus par ref par défaut, sans liaison indépendante de chaque lecture au SHA de base rapporté par la PR #41. Les lectures PR35 et PR33 ont, elles, été liées aux SHA explicites ci-dessus.

## Actions et sources lues

1. Découverte des capacités GitHub en lecture seule.
2. Lecture de `README.md`, `AGENTS.md`, `ROADMAP.md`, `docs/RESEARCH_CHARTER.md`.
3. Récupération de `docs/PROJECT_STATE.md` et `docs/DECISION_LOG.md` ; inspection ciblée des états pertinents et lecture des décisions D-088 à D-096.
4. Inventaire des PR récentes ; inspection des descriptions et refs des PR #34 à #41.
5. Inventaire récursif des arbres PR35 et PR33 pour localiser les sources.
6. Dans PR35, lecture de `paper/causal-persistence-ownership-01/ASTRA_FINAL_HANDOFF_FR.md`, `CLAIM_EVIDENCE_MATRIX.csv` et `MANUSCRIPT.md`.
7. Dans PR35, inspection ciblée de `FIMRCC01/out/FIMRCC01_FINAL_REPORT.md`, `FMRT01/out/FMRT01_FINAL_REPORT.md`, `PMCR01/out/PMCR01_FINAL_REPORT.md`.
8. Dans PR33, lecture de `NEXT_SCIENTIFIC_ROUTES_01R.md`.
9. Transmission au parent de deux alertes intermédiaires, puis du compte rendu complet.
10. Sur demande ultérieure du parent, rédaction locale de `science_review.md` et `science_findings.md`.

Les sorties trop volumineuses du connecteur ont été conservées en mémoire d'outil et relues par extraits ciblés ; aucune prétention de lecture intégrale des 220 767 caractères du journal des décisions n'est faite.

## OBSERVED — dans les documents inspectés

- PR35 rapporte 21 mondes admissibles sur 50, 63 cibles regroupées par monde, un effet absolu d'effacement de 0,1648 et une baisse relative descriptive de 5,57 %.
- Le manuscrit explicite la copie de concentration lors de la croissance, le couplage direct mémoire–absorption et l'équivalence du « templating » à un lissage.
- L'ownership local est non établi et son absence n'est pas démontrée ; le manuscrit corrige l'ancien raccourci « without ownership ».
- Les limites d'affectation pseudo-aléatoire, de validation croisée, de sélection de population, de masques et de traceurs sont déclarées.
- D-090 à D-096 documentent des opérateurs rejetés, des arrêts mécaniques et une non-identifiabilité ; ils n'établissent pas l'impossibilité du phénomène.
- Les PR récentes inspectées de maintenance/CI n'annoncent pas de nouveau résultat scientifique.

## INFERRED — appréciation du réviseur

- L'apport principal est une étude computationnelle et méthodologique vérifiable, pas une découverte démontrée de mémoire autonome ou de vie.
- Reprendre un simple échange de mémoire ou une coupure non qualifiée répéterait des difficultés déjà établies.
- Ajouter des mondes peut améliorer une estimation ; cela ne corrige pas à lui seul un problème d'identifiabilité mécanistique.

## HYPOTHESIS — piste proposée, non testée

Une future question distincte pourrait porter sur la restauration d'une information arbitraire perturbée au-delà de la copie passive et de la réécriture depuis l'environnement. Il faut d'abord vérifier théoriquement qu'un mécanisme permettant cette restauration existe dans le modèle choisi et qualifier les interventions.

## WHAT WOULD FALSIFY THIS?

- Un nouvel artefact scientifiquement qualifié, absent des refs inspectées, démontrant une restauration contrôlée ou une identification causale d'histoire spécifique modifierait ce bilan.
- Une équivalence du résultat à un contrôle de copie passive, ou une dépendance exclusive à l'écriture externe, réfuterait une interprétation de restauration autonome dans un nouveau test.
- Un audit des données ou du code contredisant les nombres publiés imposerait de réviser les observations documentaires ; ces nombres n'ont pas été recalculés ici.

## Échecs, limites et risques

- Aucune simulation, aucun test scientifique, aucune reconstruction statistique ni reproduction de trajectoire n'a été exécuté.
- Le résultat est une revue des sources du projet, pas une revue humaine externe ni une vérification exhaustive de toutes les branches.
- Les lignées PR33, PR34, PR35 et `main` divergent ; leurs modèles et endpoints ne sont pas agrégés.
- Les documents de gouvernance contiennent des états historiques contradictoires ; les décisions locales et leurs dates doivent accompagner toute future proposition.
- Aucune mutation distante n'a eu lieu. Les seuls fichiers écrits par ce sous-agent sont les deux comptes rendus locaux demandés.

## Handoff

Compte rendu détaillé : `science_findings.md` dans ce même répertoire.
Prochaine action du parent : intégrer les limites et antécédents pertinents au bilan/protocole, en conservant les résultats historiques et en nommant explicitement tout nouvel estimand. Ce journal n'autorise aucun lancement de monde, publication ou fusion.

## Note de rattachement documentaire

Ce journal a été intégré à la branche de reprise du 15 décembre. Les comptes rendus frères cités ci-dessus désignent les fichiers de travail intermédiaires du réviseur ; leurs conclusions utiles sont reprises dans `docs/REPRISE_2026_12_15.md`. Ils ne constituent pas des résultats expérimentaux supplémentaires.

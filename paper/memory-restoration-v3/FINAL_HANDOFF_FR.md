# V3 — passation finale à Tommy (passage 7/10)

**Candidate anglaise pour relecture d'auteur, pas pour dépôt immédiat.** Clôture anticipée : les tâches scientifiques prévues sont couvertes, la revue finale indépendante est disponible, et le créneau du 15 décembre est terminé. Aucun nouveau monde, paramètre, gel, calcul d'observation ou V4 dans ce passage. Ne pas prolonger la série automatiquement.

## Deux fichiers à relire

- [PDF anglais, 28 pages](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/31ed83ce79f692c6789115f39398cd3d503821be/paper/memory-restoration-v3/manuscript/main.pdf), nom de dépôt `Lepesteur_Causal_Persistence_V3.pdf`, 922 171 octets, SHA-256 `76e65546b3fbeff5640470847bf35f4faae651a73c118cf863afd3fae9f59297`.
- Archive autonome `Lepesteur_Causal_Persistence_V3_Source_Data.zip`, 10 228 880 octets, 252 membres, SHA-256 `e30b5d8c22c9e692af5304bc1296f866ba9b9927653fc2a72ab8b71d36255d4e`. La copie privée livrée à Tommy a été rematérialisée et intégralement vérifiée. Le PDF contenu dans le ZIP est la référence exacte ; une copie PDF séparée peut porter des métadonnées de distribution supplémentaires.

[Instructions et descriptif anglais](RELEASE.md) · [Métadonnées candidates](ZENODO_METADATA.json) · [Carte de licences](LICENSE_OR_LICENSE_MAP.md) · [Preuves de livraison](FINAL_DELIVERY.json). Les sources, données et PDF de référence sont ceux du commit `31ed83ce79f692c6789115f39398cd3d503821be`. Cet ajout de passation n'altère pas les octets du paquet contrôlé.

## Ce que dit réellement la science

| Expérience | Observation bornée |
|---|---|
| V2 historique | 21/50 mondes admissibles ; effacement : baisse moyenne de 5,57 % de l'absorption ultérieure dans la population retenue. L'avantage exclusif local n'est pas établi, ni son absence démontrée. |
| MR00 | Deux mondes de développement ; la baisse de distance au témoin peut découler de la disparition du motif intact. Le retour après dommage local est essentiellement réécriture avec écriture active. |
| MR01 | Sur deux paires, après effacement global des deux champs et +16 pas, retour de contraste rapide à 42,39 % et 42,13 % de l'écart initial ; inversion de signe lente. |
| MR02 | Deux mêmes mondes : égaliser N à l'instant de l'effacement réduit de 99,58–99,62 % le contraste à +16 par rapport à l'effacement seul, même canal et même monde. Écriture coupée : champs effacés restent nuls. |
| MR03 | Six fonds (deux réutilisés, quatre inédits dans MR03) ; N et c égalisés une fois : 0,0131–0,0501 % du contraste effacement-seul à +16 dans les quatre nouveaux. La prédiction de signe échoue dans les six. Le contrôle conservant la carte globale de densité reproduit le faible résidu dans cette intervention construite. |
| MR04 | Interaction normalisée 0,0787–0,1399 % de la plus petite contribution ; 8/8 comparaisons dépendantes au-dessous du seuil gelé de 1 %. |
| MR05 | Six fonds réutilisés : 12/12 comparaisons dépendantes montrent une influence des premiers blocs malgré les 28 derniers pas identiques ; modèle géométrique à un taux rejeté. |
| MR06 | Six mêmes fonds, trois calendriers nouveaux : 24/24 signes, seulement 14/24 erreurs relatives respectent 1 %. Les 12 erreurs signées anciennes sont positives. Rejet du modèle à deux taux à la précision gelée, sans ajustement après coup. |

**INFÉRÉ :** l'environnement et la distribution matérielle peuvent conserver des traces qui alimentent une nouvelle écriture ; la récupération apparente n'est pas l'équivalent d'une restauration autonome du champ supprimé. Ni l'exclusivité du support, ni la cognition, ni une plausibilité minérale ne sont démontrées. Les 21 mondes de V2 et les six supports MR ne sont pas un échantillon commun. Les canaux, paires et lags ne sont pas des mondes indépendants.

## Vérification finale

**EXÉCUTÉ :** depuis un nouveau conteneur et une extraction de l'archive privée, 251/251 empreintes passent avant et après les tests ; 251/251 objets utiles concordent avec les blobs Git du tree complet `45da4910b0c0c39c77aac60977e76d2d669d28ff` (README et PDF de racine nommés pour livraison ; seul SHA256SUMS est généré). 165/165 tests ciblés passent en 17,07 s, avec un avertissement de dépréciation du plugin anyio/pytest. Quatre audits passent, dont celui de livraison avec blocages déclarés. Quatre lecteurs décimaux MR03–06 exécutés. PDF : 28 pages, texte extractible, cinq dernières pages visualisées.

**Revue indépendante :** [clôture Claude](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/907dc39effd43251292e181c1e47cb247ad702ce/docs/coordination/NUIT_2026_12_15.md) ; [rapport X5](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/e90910c4801d639753d19f13213a33754593564d/research/xcheck/X5_V2_V3_CONTINUITY.md). Claude confirme ses rejeux MR00–MR06 dans un autre environnement AVX-512 : 6 784 transitions hors sham cumulées (128+512+256+2688+512+1536+1152), non indépendantes. Son rapport final constate F1/F3/F4 traités et F2 ouvert. Son lecteur X5, repris sans modification et exécuté ici sur les octets du ZIP, confirme 115/115 nombres distincts, 8/8 préfixes des commits V2, 150/171 phrases de réserve verbatim et 21 modifiées. **Écart documentaire résolu :** le JSON archivé par Claude à la clôture (blob `8b43c24e0790b05cfbb1719908f83b2a1d7a7248`) présente encore le SHA antérieur de main.tex `5cf96330...` et 3/8 commits. Le nouveau calcul sur `5e7b73ea...` confirme la clôture, pas l'ancien JSON. Aucune divergence de chiffres scientifiques. Voir FINAL_DELIVERY.json. Pas d'écriture sur sa branche.

**NON TESTÉ :** reproduction ARM/Windows, nouveaux paramètres, nouvelles graines, ancienne campagne 03G/03M, réplication par un autre moteur. Claude n'a pas accédé directement à Zenodo (403) et n'a pas reconstruit le ZIP. Son score subjectif de relecture reste **79/100** (pas une probabilité ni un indice scientifique). Pas de V4.

## À faire par Tommy avant toute mise en ligne

1. Lire les 28 pages, en particulier le résumé, section 7, les limites et déclarations. F2 demeure ouvert. Confirmer explicitement que les chiffres, déclarations, contributions et responsabilité d'auteur sont acceptés. Après accord, mettre à jour le statut « Author review draft », la phrase de responsabilité, les métadonnées et reconstruire PDF et ZIP. Les notes de métadonnées actuelles contiennent une formulation proposée de responsabilité (« the author assumes responsibility for the content ») : elle **ne constitue pas** une approbation déjà acquise et ne doit pas être copiée au dépôt avant accord.
2. Choisir et confirmer les conditions de réutilisation pour les nouveaux scripts, sources du moteur et données. Le paquet V2 précis couvre ses propres scripts sous Apache-2.0 et son manuscrit sous CC BY 4.0 ; cela ne suffit pas pour licencier les ajouts séparés. Une option est une carte composant par composant, distinguant le manuscrit, les données et le code, après contrôle des droits. Ne pas déclarer une licence globale par déduction. Aucun changement de licence fait ici.
3. Une fois les deux points résolus, relancer les audits et tests de [RELEASE.md](RELEASE.md), produire deux nouveaux fichiers et leurs empreintes. Créer une nouvelle version depuis [V2 déposée](https://doi.org/10.5281/zenodo.21948773), pas un nouveau concept ni une nouvelle entrée isolée. V1 : `10.5281/zenodo.21403458` ; concept : `10.5281/zenodo.21403457`. Laisser Zenodo attribuer le DOI V3. Aucun DOI V3 n'existe dans ce dossier.

**Prochaine action autorisée :** la relecture personnelle de Tommy et sa décision de licence, pas une simulation ni un dépôt par un agent. Aucun changement d'automatisation, fusion ou publication.

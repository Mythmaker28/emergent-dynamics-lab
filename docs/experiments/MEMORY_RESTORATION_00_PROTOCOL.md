# MEMORY-RESTORATION-00 — attribution d'une restauration après dommage

**Statut : DRAFT_DESIGN_NOT_RUN.** Proposition du 15 décembre 2026. Zéro monde, zéro résultat, zéro qualification d'instrument dans cette version.

## 1. Question et portée

Lorsqu'une région endommagée retrouve un état proche de sa continuation intacte, quelles opérations ont fourni cette reconstruction ?

Ce protocole concerne d'abord le substrat de mémoire construite documenté par la PR #35, au commit `298b670d961e4915753e2cfcba0b96738af63284`. Il ne suppose pas que cette architecture soit celle de Route E sur main. Le transfert vers le réseau matière/liaisons ou vers un matériau minéral réel demanderait une justification distincte.

L'objectif initial est une mesure attribuable de la restauration régionale. L'autonomie, la propriété locale de l'information, la cognition, la reproduction et la plausibilité géochimique restent des questions supplémentaires.

## 2. Ce que les équations permettent déjà de prédire

Le [supplément de PR35, S2.3](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/298b670d961e4915753e2cfcba0b96738af63284/paper/causal-persistence-ownership-01/SUPPLEMENT.md) donne, pour chacun des deux champs de concentration mémoire :

```text
m_new = clip(m + dt * alive *
             [eta_w * Psi - eta_d * m
              + (D_m + eta_t / 4) * Lap(m)],
             -1, 1) * alive

D_m + eta_t / 4 = 0.0125
```

Cette expression est une sous-étape du moteur, après transport/croissance ; elle ne remplace pas le moteur couplé.

- Sans écriture, le lissage transporte l'information spatiale restante et l'oubli l'atténue.
- La croissance et le retrait uniforme conservent la concentration mémorielle par copie proportionnelle pour une densité positive, hors intervention du plancher numérique ou d'une projection. Les effets de ces exceptions doivent être comptabilisés séparément.
- Sans écriture et avec les deux champs entièrement nuls, zéro est invariant. Un retour non nul signale une source non recensée, une fuite ou un défaut.
- Un retour local vers la continuation intacte peut être expliqué par des traces présentes ailleurs. Une correction d'erreur distribuée utilise de la redondance ; elle n'a pas à créer un gain global d'information.
- L'équation actuelle ne spécifie pas de terme indépendant de restauration d'un motif de référence.

Une nouvelle campagne ne doit pas servir uniquement à redémontrer ces identités. La première contribution utile serait l'instrumentation vérifiable de leur rôle dans la dynamique couplée.

## 3. Questions séparées

| Question | Mesure proposée | Conclusion maximale |
|---|---|---|
| La région retrouve-t-elle un motif, pas seulement une moyenne ? | Erreur spatiale par rapport au clone intact, par canal et région. | Rapprochement de deux états sous la convention annoncée. |
| D'où provient le changement ? | Bilan discret par sous-opération et flux à travers la région. | Attribution comptable sur la trajectoire observée. |
| Le motif contient-il une histoire discriminable ? | Comparaison ultérieure d'histoires appariées, indépendantes de l'initialisation, avec lecture gelée. | Information historique décodable dans la procédure. |
| Cette restauration change-t-elle une fonction physique ? | Un endpoint fonctionnel distinct, défini avant données. | Effet fonctionnel conditionnel au modèle. |

Les deux dernières questions ne sont pas incluses dans le premier pilote. Une identité comptable ne décompose pas causalement toutes les rétroactions. Aucune somme composite de mémoire, identité, survie ou renouvellement n'est créée.

## 4. Admission avant données nouvelles

Il faut sélectionner et consigner un commit exact du moteur et un ensemble de checkpoints de développement. Un fichier incomplet, une observation périodique ou un résumé ne sont pas un checkpoint.

Chaque checkpoint doit contenir l'état physique complet, les deux champs mémoire extensifs, les cohortes si utilisées, l'état du générateur aléatoire, l'horloge, les paramètres, les conditions de bord et tout état auxiliaire nécessaire à la reprise. La qualification vérifie :

1. reprise sérialisée identique à la continuation de référence ;
2. clone intact et clone sham identiques ;
3. instrument de journalisation passif : mêmes états avec et sans collecte ;
4. absence de label d'histoire, d'ID de cible ou de masque d'observation dans les lois physiques ;
5. conservation et domaine numérique vérifiés selon les invariants propres au moteur ;
6. accès à toutes les sous-étapes nécessaires au bilan.

L'audit D-093 a déjà constaté une absence de checkpoint exact admissible dans son périmètre. Ce protocole ne présume pas que ce défaut soit résolu ailleurs. D-090 et D-096 interdisent de traiter une greffe ou une frontière forcée non qualifiée comme intervention propre.

## 5. Famille de comparaisons

Pour chaque checkpoint admissible et chaque condition d'écriture, créer trois clones depuis les mêmes octets :

- **Intact** : aucune opération de dommage.
- **Sham** : parcours de la même opération, amplitude de dommage nulle.
- **Dommage local** : effacement préspécifié des deux champs mémoire dans une région R ; autres champs inchangés à l'instant de l'opération.

La région R est définie avant l'intervention selon une règle géométrique gelée et utilisée pour tous les clones. L'effacement est un changement d'état explicite, pas un événement prétendument spontané ou thermodynamiquement gratuit. Sa modification de chaque grandeur est enregistrée.

Deux conditions séparées sont envisagées : écriture habituelle et écriture désactivée (`eta_w = 0`). Ce paramètre est identique dans les trois clones d'une condition. Les conditions ne sont pas regroupées ; couper l'écriture peut changer toute la trajectoire couplée.

Aucun nouvel obstacle, bord réfléchi, clamp environnemental ou mur artificiel n'est ajouté pour fabriquer un « intérieur ». Aucun échange réciproque de régions n'est nécessaire au premier protocole.

Un contrôle supplémentaire efface les deux champs mémoire partout avec écriture désactivée. Il vérifie uniquement l'invariance de zéro, pas l'effacement de toute information historique dans les autres variables du système.

## 6. Mesures et convention spatiale

Pour chacun des deux canaux k, rapporter séparément l'erreur quadratique spatiale entre le clone endommagé et son clone intact :

```text
E_k,R(t) = mean over the predeclared cells of R:
           [m_k,damaged(x,t) - m_k,intact(x,t)]**2
```

Cette mesure n'est pas un score d'identité. Le support géométrique est fixe et ses poids sont communs aux clones. La norme, l'erreur moyenne, les amplitudes et les motifs complets sont conservés ; la seule moyenne ne suffit pas.

Les conventions de faible densité et de disparition doivent être gelées. Une perte de matière peut faire tendre les champs vers zéro dans les deux clones : elle ne sera pas appelée réparation. Rapporter donc, avec l'erreur, la masse dans R, l'occupation de R et la norme du motif intact. Si le signal de référence disparaît ou si la région perd son support, classer le cas comme non interprétable pour la restauration, avec cause explicite.

Ces cas restent dans l'inventaire des checkpoints initialement admis. Toute proportion ultérieure distinguera restauration mesurable, absence de restauration mesurable et perte d'interprétabilité ; elle ne sera pas calculée uniquement sur les régions qui ont conservé leur support sans annoncer ce conditionnement.

Évaluer le même écart sur le domaine entier comme diagnostic de redistribution. Ne pas exiger que l'information globale augmente. Une région fixe définit un résultat eulérien : elle ne suit pas une entité mobile. Un protocole de suivi matériel serait une version distincte, qualifiée séparément.

## 7. Bilan discret indispensable

Pour chaque pas, canal et cellule, conserver l'état avant/après chaque sous-opération native. Reconstituer séparément :

- transport entrant et sortant de mémoire extensive ;
- ajout lors de la croissance et retrait de matière ;
- écriture du signal d'expérience ;
- oubli ;
- diffusion et lissage ;
- division par la densité et plancher numérique ;
- application du masque vivant ;
- clipping et autres projections numériques.

Les contributions sont exprimées dans des unités compatibles ; ne pas additionner directement concentration et mémoire extensive. Les écarts dus au changement de densité sont explicites.

La somme doit reconstruire l'état final selon la tolérance gelée `abs(error) <= 1e-12 + 1e-10*abs(reference)`, sous réserve que la référence et les unités soient celles du moteur qualifié. Conserver les résidus par cellule et opération ; une faible moyenne globale ne compense pas une erreur locale.

Ce bilan s'appuie sur le véritable ordre d'exécution. Il ne réapplique pas des termes de la sous-étape mémoire à une géométrie fictivement figée pour prétendre expliquer la dynamique complète.

Dans la sous-étape mémoire, écriture, oubli et termes spatiaux sont des contributions additives évaluées à partir du même état d'entrée. Leur séparation comptable ne doit pas devenir une application séquentielle qui recalculerait chaque terme après le précédent. Conserver les opérandes communs, la somme avant projection, puis les résidus de clipping et de masque dans leur ordre effectif. Les différences avant/après sont réservées aux véritables sous-étapes natives ; elles ne suffisent pas à attribuer un terme individuellement lorsque plusieurs termes sont appliqués ensemble.

## 8. Contrôles de l'instrument

| Contrôle | Attendu | Erreur détectée |
|---|---|---|
| Sham identique | États et traces identiques au clone intact. | Effet de l'instrument ou de l'opérateur nul. |
| Zéro global, écriture coupée | Mémoire nulle à chaque sous-étape. | Source cachée ou fuite. |
| Motif local endommagé avec mémoire autour | Le lissage peut réduire l'erreur régionale. | Faux diagnostic d'une restauration active distincte. |
| Champ intact qui décroît vers zéro | La baisse d'erreur ne suffit pas à conclure. | Convergence triviale par oubli. |
| Perte de matière dans R | Support perdu signalé, pas réparation. | Effet du masque/dénominateur. |
| Écriture commune après deux histoires différentes | Même état final possible ; l'histoire initiale n'est pas réputée retrouvée. | Réécriture environnementale confondue avec mémoire. |
| Ligne de bilan manquante, dupliquée ou modifiée | Échec de reconstruction détecté. | Comptabilité auto-validante. |

Un cas de correction d'erreur construit peut ultérieurement vérifier la sensibilité d'un instrument de restauration historique. Il devra être étiqueté contrôle positif artificiel et séparé du substrat étudié. Aucun contrôle positif de restauration historique n'est fourni par cette version ; elle ne certifie donc pas cette capacité de mesure.

## 9. Paramètres à fixer avant un pilote

Cette version est un protocole de conception, pas une préenregistration achevée. Elle ne contient pas de seuil choisi après résultats. Avant un pilote, enregistrer :

- moteur/commit exact, checkpoints admis et preuves de clonage ;
- règle de région, taille du dommage et canal(s) affecté(s) ;
- horizon, cadence et conventions de support/perte de signal ;
- tolérances, exclusions, liste des comparaisons et formats bruts ;
- nombre de mondes originaux et plan d'agrégation par monde ;
- limite de calcul et arrêt technique ;
- données de développement déjà vues, données fraîches et règle de séparation.

Toutes les exclusions et tous les incidents doivent rester dans l'inventaire. Les cibles d'un même monde ne sont pas des répétitions indépendantes. Les marges de restauration et un calcul de puissance éventuel appartiennent à une étape ultérieure, après qualification de la mesure.

## 10. Interprétation et arrêt

- Restauration apparente expliquée par lissage/transport/copie : résultat compatible avec le mécanisme existant.
- Mémoire réécrite à partir du milieu : nouvelle écriture, sans preuve de récupération de l'histoire perdue.
- Résidu inexpliqué du bilan : défaut à auditer avant toute interprétation.
- Checkpoint, sham ou passivité non qualifiés : la question scientifique reste non testée.
- Une future restauration historique fonctionnelle : résultat propre au modèle ; la naturalité et l'autonomie demandent d'autres preuves.

Les nutriments sont des variables du simulateur. Leur consommation ne fournit pas, sans modèle thermodynamique supplémentaire, un coût énergétique en joules.

## 11. Première tâche d'implémentation

Créer une instrumentation de bilan qui observe les sous-étapes existantes, puis qualifier clonage, sham, passivité et contrôles synthétiques. Ne lancer aucune nouvelle famille scientifique pendant cette qualification. Si l'état nécessaire ne peut pas être récupéré ou si les bilans ne ferment pas, documenter le défaut précis.

Cette tâche prolonge le travail demandé sur le projet ; elle ne modifie aucun record d'autorisation d'une campagne Route E historique. Le présent protocole n'est pas une autorisation confirmatoire ni un sceau de validité.

## 12. Sources du dépôt

- [Manuscrit et limites](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/298b670d961e4915753e2cfcba0b96738af63284/paper/causal-persistence-ownership-01/MANUSCRIPT_RESOLVED.md).
- [Supplément S2 et S3 : équations et écriture](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/298b670d961e4915753e2cfcba0b96738af63284/paper/causal-persistence-ownership-01/SUPPLEMENT.md).
- [D-089 à D-096 : interventions, checkpoints, identifiabilité](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/3e0e13b71c976d6dcf9602310084c908b8885541/docs/DECISION_LOG.md).
- [Pilote Route E : limites géométriques et du traceur](https://github.com/Mythmaker28/emergent-dynamics-lab/blob/3e0e13b71c976d6dcf9602310084c908b8885541/docs/individuation/ROUTE_E_PILOT_READINESS_00_REPORT.md).
- [Bilan de reprise](../REPRISE_2026_12_15.md).


# MEMORY-RESTORATION-00 · outil et reproduction

[Résultats et figure](../../results/memory-restoration-00/pilot-01/README.md) · [manifeste](manifest.json) · [protocole original](../../docs/experiments/MEMORY_RESTORATION_00_PROTOCOL.md)

La [PR 43](https://github.com/Mythmaker28/emergent-dynamics-lab/pull/43) part du sommet de la [PR 35](https://github.com/Mythmaker28/emergent-dynamics-lab/pull/35) à `298b670d961e4915753e2cfcba0b96738af63284`. La [PR 42](https://github.com/Mythmaker28/emergent-dynamics-lab/pull/42) ne fournit ici que le protocole original, octets inchangés à `53ebb83ac48d4bfa4be37d0f2c6de85703d28b1d`. Son statut de conception décrit le document à cette date. Aucun instrument Route E, seuil de renouvellement, moteur historique de campagne ou monde de l’étude 03G n’est utilisé pour l’inférence.

## Depuis un clone Git

La capsule historique impose des fins de ligne CRLF à certains fichiers. Un clone ordinaire peut donc échouer avant le premier test avec `PR35 source mismatch`. Pour vérifier l'ensemble MR00–03, créer une copie de calcul dans un dossier neuf, sans changer les réglages Git ni modifier la capsule. Le préparateur refuse les divergences autres qu'une conversion CRLF uniforme qui restitue exactement les octets attendus. Depuis l'archive V3 extraite avec les empreintes vérifiées, la préparation est facultative.

```bash
python -I -S research/portable_mr03.py prepare /tmp/edl-review
cd /tmp/edl-review
python -m pytest -q research/mr00 research/mr01 research/test_write_sources_mr01.py research/mr02 research/mr03 research/test_verify_mr03_patterns.py research/test_portable_mr03.py
python -I -S research/verify_mr03_patterns.py
python -m research.portable_mr03 replay mr02
python -m research.portable_mr03 replay mr03
```

La commande `replay` conserve les empreintes des états, les mesures et les bilans stricts. Seules les trois composantes auxiliaires de l'écriture active sont comparées au critère gelé. Une recompression des mêmes données est enregistrée séparément. L'option explicite `--allow-python-patch` accepte un autre correctif de CPython 3.12 en conservant toutes les autres exigences numériques et en consignant la version réelle. Les pilotes gelés restent inchangés.

## Exécuter depuis la racine

Session isolée sans débogueur ni couverture par traçage. Environnement vérifié sous Linux x86-64, CPython 3.12.16. Les versions et empreintes des fichiers sont figées dans le manifeste. Le pilote refuse un environnement numérique incompatible. L’égalité entre architectures reste non testée.

```bash
python -m pip install numpy==2.3.5 matplotlib==3.10.8 scipy==1.17.0 pytest==8.4.2
python -m pytest -q research/mr00
python -m research.mr00.pilot bench /tmp/mr00-dev
python -m research.mr00.pilot pilot /tmp/mr00-replay
python -m research.mr00.audit /tmp/mr00-replay --compare results/memory-restoration-00/pilot-01
```

Utiliser un chemin neuf à chaque fois. Le mode `bench` traite exclusivement la graine de développement. Le mode `pilot` réexécute l’inventaire gelé et refuse d’écraser un dossier, y compris partiel. Le dernier contrôle relit l’archive, vérifie les empreintes, reprend le moteur pour chaque transition, valide les champs et confronte les résumés aux résultats publiés dans cette branche. Les chronométrages varient. Pour lire directement l’archive séparée fournie avec le premier lot ou recalculer la figure et le CSV à partir des séries du dépôt, utiliser respectivement

```bash
python -m research.mr00.audit results/memory-restoration-00/pilot-01 --archive /chemin/MR00-cellwise.zip
python research/report_mr00.py
```

Le second programme est propre à ce lot terminé. Il réécrit uniquement la figure et le CSV dérivés. Pour contrôler un checkpoint, sans lancer un monde, utiliser par exemple

```python
import gzip
from pathlib import Path
from research.mr00.checkpoint import loads
from research.mr00.ledger import observe

root = Path("results/memory-restoration-00/pilot-01")
engine, state, seed = loads(gzip.decompress((root / "73125101.npz.gz").read_bytes()))
next_state, ledger = observe(engine, state)
print(seed, state.step, next_state.step, abs(ledger["err_extensive"]).max())
```

## Source et domaine de validité

[Le manifeste de l’article](../../paper/causal-persistence-ownership-01/INPUT_MANIFEST.json) relie la capsule à `06fd9524f5c7ffb329ee850a10bd9959f2f0bde5`. [source.py](source.py) contrôle son SHA-256 et ceux des modules edlab et de [causal_confirm.py](../../paper/causal-persistence-ownership-01/source_model/experiments/individuation/causal_confirm.py). Il limite la résolution des imports absolus à la capsule pendant le chargement. Utiliser un processus dédié. La construction suit `seed_world`, `build(MEM_INTACT)` et [MultiChannelMemoryEngine.step](../../paper/causal-persistence-ownership-01/source_model/edlab/experiments/sc_mcm/engine.py). La graine initialise un générateur local, détruit après initialisation. La continuation ne comporte ni tirage ni forçage en attente. L’expérience utilise 800 pas sans histoire assignée puis une intervention locale à géométrie fixe, sans clonage fictif des observations historiques.

[checkpoint.py](checkpoint.py) ne prend en charge que les frontières de pas de C1c non forcé avec écriture normale ou coupée. Le NPZ lie rho, U, V, c, N, les 12 cohortes C, uptake, les deux champs extensifs Mf, l’horloge, les paramètres, les bords périodiques et la provenance aléatoire. Le résumé SHA-256 vérifie les octets et les métadonnées. Le temps entier détermine la cohorte d’alimentation. Changer les cohortes d’origine dans les contrôles ne change aucune variable physique.

## Lire le bilan

[ledger.py](ledger.py) échantillonne les variables locales de la fonction native par événements de ligne CPython. Les points de lecture dépendent du fichier vérifié. Toute nouvelle source, tout changement de traçage ou de règle physique exige une nouvelle qualification. Les clones avec collecte sont comparés aux états sans collecte. Les bras intact et sham doivent aussi donner des traces identiques. Les cibles et les poids ne sont jamais passés à la physique.

- `face_y/x` désignent les flux signés de mémoire par unité de temps. La direction du flux total de matière détermine le donneur. Les champs `incoming` et `outgoing` incluent dt. Les séries régionales comptent seulement les traversées de la frontière, avec vérification par la somme des divergences.
- `Mf_transport`, `Mf_growth`, `Mf_input` délimitent transport, copie avec croissance, puis retrait. `copy_clip` décrit la part de la copie due à la limitation de l’absorption et se trouve déjà dans `copy`. À chaque étape, pour s = max(rho, ε), la variation de concentration vaut [ΔMf − m ancien × Δrho − m ancien × Δ(s − rho)] / s final. Les clés `amount_*`, `density_*`, `den_floor_*` décomposent cette identité et `dc_*` en donne la somme. La concentration à la frontière de croissance sert uniquement au diagnostic.
- `psi` utilise N après absorption, c avant mise à jour et l’écart d’absorption à la moyenne vivante. `write`, `forget`, `template` et `diffuse` viennent du même `m_input` et incluent dt et le masque de taux. Le coefficient spatial combiné vaut 0,0125. `preclip`, `clip`, `mask` séparent la somme, la correction de saturation et le retrait final. Une cellule sous le seuil peut encore influencer ses voisines dans le calcul spatial.
- Pour la fermeture extensive, additionner à Mf initial le transport net, la copie, le retrait, `floor` = (rho − s) × m_input et les six changements intensifs multipliés par la densité finale. Pour la fermeture en concentration, additionner à m initial les trois `dc_*` puis les six changements intensifs. Les résidus `err_*` sont vérifiés cellule par cellule, sauf les contrôles globaux explicitement nommés `mass` et `memory_flux`. Le critère est |erreur| ≤ 1e−12 + 1e−10 × |référence|.
- L’archive a un NPZ par `graine/{off,on}/{ref,damaged}/pas.npz`. Ouvrir avec `allow_pickle=False`. Le pas 000 donne l’état après intervention. Les autres contiennent l’état complet en fin de pas et les champs du bilan préfixés par `ledger_`. Le sham a été calculé indépendamment avant déduplication. Les séries JSON compressées sont indexées par canal puis pas. Les fichiers JSON non compressés détaillent les contributions sur les deux branches et les maxima des résidus. Les pertes de support rendent les projections indisponibles pour toute la comparaison, sans enlever la ligne d’inventaire.

Le contrôle de zéro global concerne seulement les deux champs de mémoire. Les autres champs physiques peuvent transporter de l’information. Une restauration locale pourrait exploiter une redondance ailleurs sans augmenter l’information globale.

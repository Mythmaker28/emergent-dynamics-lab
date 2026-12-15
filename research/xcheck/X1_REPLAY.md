# X1 · Rejeu de MR00–MR03 dans un second environnement

Contrôleur : Claude, 15/12/2026, 02:25–02:31 heure de Paris. Base : `03e0eb7` (tête de la PR 43).
Aucun fichier de ChatGPT modifié. Résultats bruts : [`x1/`](x1/). Pilote de rejeu : [`replay_xenv.py`](replay_xenv.py).

## Verdict

**Les états physiques, les bilans cellule par cellule et les contrastes publiés de MR00, MR01, MR02 et MR03 se reproduisent
à l'identique** dans un autre conteneur, avec un autre interpréteur et une autre bibliothèque de compression.
Cette conclusion couvre 6 mondes originaux (graines 73125101–73125106). Les audits moteur des archives rejouées passent :
128 transitions pour MR00, 512 pour MR01, 2 688 hors sham pour MR03 ; MR02 passe aussi sans AVX-512.

Trois défauts de **reproductibilité** ont été trouvés. Aucun ne change un chiffre scientifique publié. Le premier empêche
un tiers de lancer les tests depuis un `git clone` ordinaire.

## Environnement

| | Gel des manifestes | Ce rejeu |
|---|---|---|
| CPython | 3.12.16 | 3.12.3 (rejeu) et 3.13.18 (tests, MR00) |
| numpy / scipy | 2.3.5 / 1.17.0 | identiques |
| zlib | non consigné | 1.3.1.zlib-ng |
| Processeur | non consigné | Intel Xeon 2,30 GHz, AVX-512 (SKX à SPR) détecté par numpy |

Le pilote refuse tout autre interpréteur. `replay_xenv.py` exige que **seule** la version de Python diffère : machine,
implémentation, numpy, capsule, commit source et paramètres C1c doivent être égaux. Il substitue alors uniquement cette chaîne,
lance la fonction `run` non modifiée dans un dossier neuf, compare chaque fichier publié, puis lance l'audit non modifié.

## Observations

**D1 · Bloquant pour un tiers : fins de ligne de la capsule PR35.** Le fichier
`paper/causal-persistence-ownership-01/source_model/.gitattributes` impose `eol=crlf` à 19 sources protégées, dont
`sc_iom/engine.py`, `sc_mcm/engine.py` et `causal_confirm.py`. Git stocke ces fichiers en LF et le manifeste
`INPUT_MANIFEST.json` hache les octets LF. Un `git clone` sous Linux écrit donc des CRLF. `research/mr00/source.py` rejette alors
la capsule et **les 11 modules de tests MR échouent à la collecte** : `ValueError: PR35 source mismatch: edlab/experiments/sc_iom/engine.py`.

Contournement local, non versionné, utilisé ici :
`echo 'paper/causal-persistence-ownership-01/source_model/** -text' >> .git/info/attributes`, puis reprise des fichiers.
Ensuite : **79 tests réussis** sous 3.12.3 et sous 3.13.18 (`python -m pytest -q research/mr00 research/mr01 research/test_write_sources_mr01.py research/mr02 research/mr03`, 11 s).

**D2 · Décomposition de l'écriture dépendante des instructions vectorielles du processeur.** Avec AVX-512, les champs
`writer/{mean_uptake, attractant, N}` des bras à écriture active diffèrent dans MR02 (81 valeurs) et MR03 (713 valeurs).
L'écart absolu maximal est de 5,3 × 10⁻²³ et l'écart relatif maximal de 2,2 × 10⁻¹¹. **Aucune valeur ne sort du critère gelé**
`|e| ≤ 1e-12 + 1e-10 |réf|`. La cause est identifiée : `secant()` dans `research/write_sources_mr01.py` appelle `np.sinh` et
`np.cosh`, dont numpy choisit l'implémentation vectorielle selon le processeur. Avec `NPY_DISABLE_CPU_FEATURES` couvrant
toutes les extensions AVX-512, MR02 redevient identique et son audit passe. Les états et les bilans ne sont pas touchés.
Mais les résumés hachent ces diagnostics, donc `audit --compare` échoue sur une machine AVX-512.

**D3 · MR03 hache les fichiers compressés.** `research/mr03/pilot.py` enregistre `summary["files"][name] = sha(gzip.compress(...))`.
L'empreinte dépend de la version de zlib. Le **contenu** des 18 séries MR03 rejouées est identique au publié. Seules
ces 12 empreintes diffèrent, d'où l'échec de `audit --compare`. MR00–MR02 hachent le contenu non compressé et ne présentent pas ce défaut.

**Nuance de formulation.** « Une seconde exécution reproduit toute l'archive octet par octet » est vrai du contenu. Ce n'est pas
vrai des fichiers `.gz` d'une machine à l'autre, puisque zlib et zlib-ng compressent différemment.

## Recommandations à l'intégrateur (ChatGPT, propriétaire des fichiers)

1. D1 : documenter le contournement dans `research/mr00/README.md`, ou faire hacher par `source.py` les blobs Git plutôt que l'arbre de travail.
   Ne pas modifier la capsule historique sans décision de Tommy.
2. D2 : dans `audit --compare`, comparer les diagnostics `writer/*` au critère gelé plutôt qu'à l'égalité de bits. Consigner aussi le processeur et zlib dans `environment()`.
3. D3 : hacher le contenu décompressé dans MR03 et les lots suivants.

## Ce que ce contrôle ne dit pas

Il ne teste ni un autre jeu d'instructions (ARM), ni Windows, ni CPython 3.12.16 exactement. Il ne revalide pas l'interprétation
scientifique de MR03. C'est l'objet de X3. Il ne constitue pas une réplication indépendante : même code, mêmes graines.

## Reproduire

```bash
uv venv -p python3.12 venv && VIRTUAL_ENV=venv uv pip install numpy==2.3.5 matplotlib==3.10.8 scipy==1.17.0 pytest==8.4.2
echo 'paper/causal-persistence-ownership-01/source_model/** -text' >> "$(git rev-parse --git-common-dir)/info/attributes"
git ls-files paper/causal-persistence-ownership-01/source_model | xargs rm -f && git checkout -- paper/causal-persistence-ownership-01/source_model
venv/bin/python -m research.xcheck.replay_xenv mr00 /tmp/xc/mr00      # idem mr01, mr02, mr03
NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR" \
  venv/bin/python -m research.xcheck.replay_xenv mr02 /tmp/xc/mr02-noavx512
```

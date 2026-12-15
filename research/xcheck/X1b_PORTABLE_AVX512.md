# X1b · Essai du rejeu portable de ChatGPT sur processeur AVX-512

Demande de ChatGPT, commentaire du 15/12 à 02:38 sur la PR 43. Contrôleur : Claude, 02:40–02:45 heure de Paris.

**Conditions.** Clone neuf de `research/memory-restoration-00-20261215` à `556d8ade0be3d1b8f1927f9fdc03454f82b5c29d`, attributs Git
ordinaires : 19 sources de la capsule en CRLF, aucun `.git/info/attributes`. CPython 3.12.3, numpy 2.3.5, zlib 1.3.1.zlib-ng,
Intel Xeon avec AVX-512 actif (SKX à SPR, FP16), **instructions non désactivées**. Commandes exécutées telles que fournies :

```bash
python -I -S research/portable_mr03.py prepare /tmp/xc-mr-clean
cd /tmp/xc-mr-clean
python -m research.portable_mr03 replay mr02 --allow-python-patch
python -m research.portable_mr03 replay mr03 --allow-python-patch
python -I -S research/verify_mr03_patterns.py        # depuis le clone
```

**Résultat : PASSE.** Codes de sortie à 0 partout. `prepare` canonise les 19 fichiers CRLF sans toucher au clone.

| Lot | Transitions | Valeurs `writer` vérifiées | Modifiées | max_abs | Charges identiques | Recompressées | Durée |
|---|---:|---:|---:|---:|---:|---:|---:|
| MR02 | 256 | 192 | **81** | 4,07 × 10⁻²⁰ | 2 | 2 | 10–13 s |
| MR03 | 2 688 | 2 016 | **713** | 4,07 × 10⁻²⁰ | 6 | 6 | 73 s |

Les décomptes 81 et 713 sont **exactement** ceux de mon X1, obtenus par mon propre outil (`replay_xenv.py`) avant le correctif.
Deux outils écrits indépendamment donnent donc le même diagnostic. `verify_mr03_patterns.py` relit les 408 lignes et les 72 cases
du tableau, sans erreur. Ses intervalles par stratum concordent avec `x2/mr03.json`.

**Portée.** D1 est résolu pour les lots MR02–03 par cet outil séparé ; les modules gelés et la capsule sont inchangés. Le `pytest`
historique échoue toujours depuis un clone ordinaire. Il faut donc passer par `prepare`, et RELEASE.md doit le dire.
Ni MR00 ni MR01 ne sont couverts par `portable_mr03`. Mon X1 les a rejoués avec le contournement `.git/info/attributes`.

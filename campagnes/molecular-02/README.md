# MOLECULAR-02 · Peut-on se fier aux paramètres consignés par REINVENT4 ?

Le 27 décembre 2026 à 13 h 55 UTC, Station a lancé trois nouvelles exécutions CPU indépendantes du processus Windows, sur Linux, avec la même version et le même modèle de référence. Les trois CSV natifs contiennent chacun 46 lignes et ont la même empreinte SHA-256. Ce sont 46 sorties répétées, pas 138 résultats distincts.

| Essai | Entrée | Compte rendu | CSV |
|---|---|---|---|
| A · référence | [TOML](records/2026-12-27/A/input.toml) | [JSON](records/2026-12-27/A/resolved.json) | [CSV](records/2026-12-27/A/output.csv) |
| B · autre température | [TOML](records/2026-12-27/B/input.toml) | [JSON](records/2026-12-27/B/resolved.json) | [CSV](records/2026-12-27/B/output.csv) |
| C · graine fournie en ligne de commande | [TOML](records/2026-12-27/C/input.toml) | [JSON](records/2026-12-27/C/resolved.json) | [CSV](records/2026-12-27/C/output.csv) |

A/B : le réglage de température change dans le compte rendu, pas les sorties sur ce cas. A/C : la graine figure dans le compte rendu A, mais vaut null dans C. Le [relevé horodaté](records/2026-12-27/receipt.json) conserve les arguments utilisés et les empreintes. La configuration enregistrée seule ne permet donc pas de reconstituer la commande C.

Le connecteur NeoMundi relit localement chaque sortie. Aucune soumission au service de mesure distant. Le test porte sur la traçabilité du générateur LSTM testé, sans jugement sur la qualité chimique, biologique ou médicale des sorties. Une réplication technique sur une autre machine ne constitue pas un audit par un tiers. Les erreurs sont conservées. Les journaux internes ne sont pas publiés.

[Contrat gelé](contract.json) · [Code](audit.py) · [Environnement CPU](versions.txt) · [Horaire](cron) · [Suivi quotidien](https://station.neomundi.org/molecular-02/resultats.json) · [Station](https://station.neomundi.org/molecular-02/) · [Expérience Windows antérieure](https://github.com/neomundi-io/neomundi-integrations/tree/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/reinvent4/experiments/reinvent-variability-v1)

Vérification locale du premier relevé, sans réseau ni modèle, Python 3.11 ou plus récent :

    python3 verify.py

Pour les jours suivants, le registre Station donne les empreintes des trois essais. Les fichiers natifs sont publiés sous /molecular-02/AAAA-MM-JJ/A/, B/ et C/ avec les noms du tableau. Une comparaison absente reste indéterminée.

## English

Three fresh CPU runs on 27 December produced identical CSVs. The recorded temperatures differed between A and B. In C, the command-line seed was missing from the resolved configuration. This checks one generator and a fixed test case. It does not evaluate chemical quality or establish an independent third-party validation. Use the offline verifier above to check file hashes, settings and ordered outputs.

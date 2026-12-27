# MOLECULAR-01 · Peut-on retrouver les conditions exactes d’une expérience ?

**3 reçus sur 3 concordent, 0 graine renseignée dans le champ prévu.** Deux sorties ont la même empreinte, la troisième diffère. Des libellés de phase indiquent les graines attendues, mais le champ seed_recorded_by_reinvent est nul dans les trois enregistrements.

Chaque jour Station télécharge à nouveau l’archive publique figée du 26 décembre, contrôle son empreinte et apparie les identifiants des trois enregistrements et des trois reçus historiques. Le résultat décrit le dossier public. Il ne prouve pas une nouvelle persistance dans la base privée. Aucune nouvelle génération, aucune évaluation de propriété chimique ou d’efficacité. Les sorties brutes ne figurent pas dans cette preuve. Le constat sur la température relève d’une expérience antérieure distincte et ne se déduit pas de ces trois reçus.

**Independent replay.** Three historical receipts matched, but no seed was recorded in the dedicated field. This is a daily integrity check of a public archive, not a new experiment.

## Protocole et vérification / Protocol and verification

Du 27 décembre 2026 au 9 janvier 2027 inclus, un contrôle par jour à 13 h 30 UTC. Première exécution manuelle à 13 h 33 UTC après gel. Reprises à 14 h 30 et 16 h 30 seulement en l’absence de succès. Une journée manquée reste manquante. Les mêmes sources sont relues à chaque date. On teste la stabilité des contrôles sans accroître la taille de l’échantillon. Aucune requête de modèle ni mesure facturée.

[Contrat gelé](https://github.com/neomundi-io/neomundi-station-public/blob/044a10350def468aaed93611bdf7632207a9cc35/campagnes/molecular-01/contract.json) · [Code](../audit01.py) · [Planification](../cron01) · [Exécution](../slot01.sh) · [Premier relevé](2026-12-27.json) · [Registre quotidien](https://station.neomundi.org/molecular-01/resultats.json) · [Fiche Station](https://station.neomundi.org/molecular-01/)

SHA-256 du premier relevé complet : b070a820e57c79d95d9f7e7812c8d16ca624e67b4c79ee844c50e11cbb075237

Les événements sont chaînés par SHA-256 du JSON canonique sans le champ sha256. Le premier relevé est ancré dans Git. Une empreinte seule ne constitue pas une signature. Les échecs conservent leur horodatage et leur classe d’erreur. Le contrôle local recalcule les résultats et le chaînage. Il ne certifie pas l'heure d’exécution ni la disponibilité passée de GitHub.

Depuis la racine du dépôt public, sous Python 3.12 avec PyYAML 6.0.1, utiliser des fichiers LF et un dossier neuf. Les sources sont épinglées au commit indiqué dans le contrat.

\`\`\`sh
git -c core.autocrlf=false clone https://github.com/neomundi-io/neomundi-integrations.git sources
git -C sources -c core.autocrlf=false checkout --detach 1ec56f53f6597d03763a18be812e42cc71d831aa
python3 -B campagnes/audit01.py molecular-01 sources verify campagnes/molecular-01/2026-12-27.json
curl -fsS https://station.neomundi.org/molecular-01/resultats.json -o molecular-01-live.json
python3 -B campagnes/audit01.py molecular-01 sources verify molecular-01-live.json
\`\`\`

## Sources

- [integrations/reinvent4/evidence/e2_qualification_20261226T225643Z.json](https://github.com/neomundi-io/neomundi-integrations/blob/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/reinvent4/evidence/e2_qualification_20261226T225643Z.json)

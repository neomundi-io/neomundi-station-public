# SHADOW-02 · Quels accès à des services IA peut-on retrouver dans un journal réseau ?

Le 27 décembre 2026 à 13 h 49 UTC, un client de test Station a ouvert trois tunnels HTTPS vers les catalogues OpenAI et Mistral et vers PyPI. Les trois appels ont abouti (HTTP 200 côté client). NeoMundi a identifié deux domaines IA sur deux, sans classer le témoin PyPI comme IA. Aucun événement illisible. La règle fictive de revue ne contient que api.openai.com. Le service Mistral, autorisé pour cet essai, ressort donc hors liste. Cela ne démontre ni une infraction ni une fuite.

## Données et limites

- [Journal Squid natif du premier créneau](2026-12-27.log) et [relevé du client et du connecteur](2026-12-27.json).
- [Données quotidiennes, lignes brutes incluses](https://station.neomundi.org/shadow-02/resultats.json) et [fiche](https://station.neomundi.org/shadow-02/).
- [Contrat](contract.json), [collecteur](probe.py), [planification](cron) et [publication](slot.sh).
- [Code du connecteur](https://github.com/neomundi-io/neomundi-integrations/tree/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/squid).

Le connecteur analyse le journal après la fermeture des tunnels. Il ne voit ni les requêtes applicatives ni leurs réponses. Les statuts HTTP applicatifs et les empreintes des réponses viennent du client. Les réponses aux requêtes authentifiées restent privées. Le journal conserve les horodatages, la durée, le volume, le client local et les destinations publiques. Aucun identifiant de salarié, interception TLS, message ni inférence. Aucun verdict sur l’efficacité des quatre autres connecteurs. Les SHA-256 permettent de vérifier l’intégrité des fichiers, sans attester à eux seuls leur origine.

Créneau manuel initial puis un passage quotidien à 14 h UTC jusqu’au 9 janvier 2027 inclus. Un seul essai par date UTC. Les erreurs ne sont pas remplacées. Le témoin est une destination non classée dans la liste gelée.

## Reproduction hors ligne

Python 3.12 et PyYAML 6.0.1. Utiliser les fichiers Git au format LF. Depuis ce dossier, avec le dépôt neomundi-integrations au commit indiqué dans le contrat dans le dossier SOURCE, exécuter :

    python3 -B verify.py 2026-12-27.json 2026-12-27.log SOURCE/integrations/squid/src

Le contrôle recalcule la classification et vérifie les empreintes sans clé et sans requête réseau. Il ne refait pas les appels historiques.

## English

Live controlled traffic, not employee traffic. Two of two AI destinations were classified and one non-AI control remained unclassified. The offline review rule marks Mistral outside the example list. The requests only list models and retrieve public package metadata. No inference or TLS interception. The local verification command above replays the raw log without credentials.

# SHADOW-01 · Que voit un responsable sécurité quand il retire une autorisation ?

**3 rapports sur 6 changent de classement.** Le retrait de l’autorisation d’api.openai.com modifie les rapports synthétiques Squid, Cloudflare HTTP et Palo Alto. Cloudflare Network, Defender et Netskope ne changent pas sur leurs exemples respectifs. Ces exemples diffèrent, ce qui exclut de classer les produits par performance.

Le dénominateur est un nombre de rapports, pas d’utilisateurs ni d’incidents. Les deux politiques relisent chaque fichier à neuf. Une ligne hors liste appelle une revue, elle ne prouve aucune violation. Cinq jeux contiennent chacun une entrée non interprétable, exclue du classement et comptée dans unparseable. Defender compte des applications agrégées, les autres des événements. Aucune capture réseau, donnée client ni inspection de contenu. Tests E1 hors ligne, aucune observation de trafic en production.

**Independent replay.** Three of six synthetic reports change when a domain is removed from the allowlist. These are policy tests on different inputs, not evidence of live incidents or comparative detection rates.

## Protocole et vérification / Protocol and verification

Du 27 décembre 2026 au 9 janvier 2027 inclus, un contrôle par jour à 13 h 30 UTC. Première exécution manuelle à 13 h 33 UTC après gel. Reprises à 14 h 30 et 16 h 30 seulement en l’absence de succès. Une journée manquée reste manquante. Les mêmes sources sont relues à chaque date. On teste la stabilité des contrôles sans accroître la taille de l’échantillon. Aucune requête de modèle ni mesure facturée.

[Contrat gelé](https://github.com/neomundi-io/neomundi-station-public/blob/044a10350def468aaed93611bdf7632207a9cc35/campagnes/shadow-01/contract.json) · [Code](../audit01.py) · [Planification](../cron01) · [Exécution](../slot01.sh) · [Premier relevé](2026-12-27.json) · [Registre quotidien](https://station.neomundi.org/shadow-01/resultats.json) · [Fiche Station](https://station.neomundi.org/shadow-01/)

SHA-256 du premier relevé complet : f5cb0b18daba8f09b433731b3c5eb04e5dfed9fb067d4d22a8c4d7ee4390c962

Les événements sont chaînés par SHA-256 du JSON canonique sans le champ sha256. Le premier relevé est ancré dans Git. Une empreinte seule ne constitue pas une signature. Les échecs conservent leur horodatage et leur classe d’erreur. Le contrôle local recalcule les résultats et le chaînage. Il ne certifie pas l'heure d’exécution ni la disponibilité passée de GitHub.

Depuis la racine du dépôt public, sous Python 3.12 avec PyYAML 6.0.1, utiliser des fichiers LF et un dossier neuf. Les sources sont épinglées au commit indiqué dans le contrat.

\`\`\`sh
git -c core.autocrlf=false clone https://github.com/neomundi-io/neomundi-integrations.git sources
git -C sources -c core.autocrlf=false checkout --detach 1ec56f53f6597d03763a18be812e42cc71d831aa
python3 -B campagnes/audit01.py shadow-01 sources verify campagnes/shadow-01/2026-12-27.json
curl -fsS https://station.neomundi.org/shadow-01/resultats.json -o shadow-01-live.json
python3 -B campagnes/audit01.py shadow-01 sources verify shadow-01-live.json
\`\`\`

## Sources

- [integrations/cloudflare-one/examples/sample_gateway_http.ndjson](https://github.com/neomundi-io/neomundi-integrations/blob/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/cloudflare-one/examples/sample_gateway_http.ndjson)
- [integrations/cloudflare-one/examples/sample_gateway_network.ndjson](https://github.com/neomundi-io/neomundi-integrations/blob/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/cloudflare-one/examples/sample_gateway_network.ndjson)
- [integrations/defender-cloud-apps/examples/sample_aggregated_apps_details.json](https://github.com/neomundi-io/neomundi-integrations/blob/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/defender-cloud-apps/examples/sample_aggregated_apps_details.json)
- [integrations/netskope/examples/sample_netskope_events.ndjson](https://github.com/neomundi-io/neomundi-integrations/blob/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/netskope/examples/sample_netskope_events.ndjson)
- [integrations/palo-alto-ai-access/examples/sample_ai_conversation_log.ndjson](https://github.com/neomundi-io/neomundi-integrations/blob/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/palo-alto-ai-access/examples/sample_ai_conversation_log.ndjson)
- [integrations/squid/examples/sample_access.log](https://github.com/neomundi-io/neomundi-integrations/blob/1ec56f53f6597d03763a18be812e42cc71d831aa/integrations/squid/examples/sample_access.log)

# Industrial AI Decision Risk — SpecBridge

La série Station couvre 24 questions et trois répétitions à chacun des trois créneaux quotidiens. Elle commence le 26 décembre 2026 et sa fenêtre se termine le 8 janvier 2027. Les créneaux sont à 15 h 30, 18 h 30 et 21 h 30 UTC. Le volume prévu est de 3 024 observations.

- [Page Station et suivi](https://station.neomundi.org/specbridge/)
- [Contrat gelé](gel.json)
- [Corpus complet](CORPUS.md)
- [Protocole, analyse et limites](PROTOCOLE.md)
- [Première projection vérifiée](premiere-projection.json)
- [Projection actualisée sur Station](https://station.neomundi.org/specbridge/resultats.json)
- [Incident du 26 décembre, méthode de mesure et contrôle public](CORRECTIF.md)
- [Script de projection](projeter.py)

## Vérification et reproduction

Le gel identifie la configuration prévue. Les empreintes des observations, sources et mesures identifient les enregistrements du registre privé. Un auditeur autorisé peut confronter ces empreintes aux enregistrements originaux et vérifier la chaîne avec `station ledger verify --path /chemin/ledger.jsonl`. Il peut recalculer la projection avec `python projeter.py /chemin/ledger.jsonl`. La comparaison porte sur les enregistrements et compteurs, car l'horodatage de projection est recalculé.

La réponse brute MCP et les textes susceptibles de reprendre des données tierces restent dans le registre privé. Les chiffres et empreintes publics permettent de consulter les résultats expurgés. La vérification complète de la chaîne et le rejeu des réponses d'origine nécessitent un accès autorisé au registre. Une nouvelle consultation de SpecBridge nécessite des accès propres et peut renvoyer des données différentes.

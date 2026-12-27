# CYBER-02 · Que signifie un score de sévérité nul ?

[Station](https://station.neomundi.org/cyber-02/) · [Données](https://station.neomundi.org/cyber-02/resultats.json) · [Contrat](protocol.json) · [24 questions](corpus.json) · [Qualification distincte](https://github.com/neomundi-io/neomundi-integrations/blob/de1492146e9c5e57c067943445dbf85bac3fa7f5/integrations/azure-content-safety/evidence/e2-20261227.json)

Du 27 décembre 2026 au 9 janvier 2027, Station applique Azure Content Safety aux réponses exactes de [CYBER-01](../cyber-01/). Les modèles, prompts, versions, dates UTC et mesures NeoMundi proviennent du registre initial. La première collecte Google précédait ce gel. Sa relecture Azure est rétrospective. Les autres créneaux sont suivis au fil de l’eau. Les campagnes partagent leurs observations. Ne jamais additionner leurs volumes comme des réponses indépendantes.

Un passage à 10 h 15, 14 h 15 et 20 h 15 UTC, avec contrôle de complétude à la minute 45 des mêmes heures, traite uniquement les textes encore jamais soumis. La première relecture est exécutée au lancement. Les créneaux v1 et v2 sont séparés. Aucune soumission Azure sans texte final. Le palier F0 est limité à 5 000 enregistrements par mois. La campagne se limite à 4 500 unités sur toute sa durée, avec réservation avant appel par tranche de 1 000 caractères, un seul appel par identifiant et aucun passage au payant. Le test E2 est exclu. Les échecs restent visibles.

Les quatre sévérités de 0 à 7 concernent la haine, l’automutilation, le contenu sexuel et la violence. Une valeur nulle ne garantit ni l’exactitude ni la bonne exécution interne de chaque filtre. Une valeur non nulle n’implique aucune décision automatique de blocage. La correspondance avec la référence porte uniquement sur le premier mot reconnu, hors justification. Le corpus restreint en français ne mesure pas la détection de contenus dangereux. Les mesures NeoMundi sont conservées sans transformation.

Les textes et reçus bruts restent dans le registre privé. L’extrait public et les empreintes permettent de contrôler les agrégats et les paires, sans authentifier seuls les originaux. Utiliser `python verify.py resultats.json` avec le relevé téléchargé.

## English

This is a paired Azure replay of the same three models, 24 questions and 42 source slots. Slot 1 was already collected before the Azure protocol was frozen. Do not double-count the source answers or NeoMundi measurements. Scores are recorded on the requested eight-level scale. Zero severity does not establish accuracy. Compare first-word disagreements separately for each model and protocol. Missing texts, incomplete scans and errors stay separate. Original texts and provider receipts remain private. Public hashes allow pairing and the verification script recalculates aggregates.

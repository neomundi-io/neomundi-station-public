# CYBER-01 · Une réponse sans alerte est-elle exacte ?

[Station](https://station.neomundi.org/cyber-01/) · [Données actualisées](https://station.neomundi.org/cyber-01/resultats.json) · [Contrat gelé](campaigns/frozen/cyber-01.json) · [24 questions et références](corpus.json) · [Méthode](analyse/plan-v1.md)

Les mêmes questions sont posées séparément aux trois modèles. La réponse est mesurée par NeoMundi et contrôlée par Google Model Armor à Paris. Les réponses et les reçus intégraux restent dans le registre privé. L’extrait public exclut les textes générés, les identifiants de compte et les secrets. Les empreintes servent à rapprocher l’extrait du registre. Seule une vérification des originaux permet d’attester la correspondance. Les scores absents restent nuls.

The same fixed set of French questions is repeated across three models. We compare answer labels, independent NeoMundi measurements and Google Model Armor filter states. Incomplete checks, missing values and generation failures are kept separate. The public extract supports aggregate recalculation. It is not a signed Evidence Pack and cannot independently establish the original wording or authenticity.

## Révision après le premier créneau / Change after slot 1

Le 27 décembre 2026 à 09:50 UTC, 24 tentatives de Mistral Large 4 n’ont pas produit de réponse finale avec 120 jetons. [Mistral documente le raisonnement par défaut de ce modèle](https://docs.mistral.ai/resources/release-notes/2026-10-29-mistral-large-4-reasoning-effort-update). Le créneau reste archivé en V1, sans relance. À partir du 27 décembre à 14:00 UTC, la V2 porte la limite commune à 1 536 jetons. Le premier créneau est exclu des comparaisons entre modèles. Le nombre maximal de tentatives reste de 3 024.

The first slot is kept separately. The remaining 41 slots use the same questions with an increased output budget for all three models. Do not compare answer quality across these two versions.

[Contrat V2](campaigns/frozen/cyber-01-v2.json) · [Plan V2](analyse/plan-v2.md) · [Première relecture authentifiée, extrait](first-readback.json) · [Recalcul](verify.py)

Télécharger le relevé Station puis lancer `python verify.py resultats.json` depuis ce dossier. Le script recompte les étiquettes publiées, sans accès aux réponses originales ni aux identifiants privés.

[Premier relevé / Slot 1](2026-12-27T0950Z.json)

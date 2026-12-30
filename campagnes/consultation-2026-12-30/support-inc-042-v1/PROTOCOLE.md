# Support INC-042, protocole comparatif v1

## Plan scientifique

Le cabinet Alizé, le ticket et les pièces sont fictifs. L’étude observe la
stabilité d’une recommandation métier sur un dossier constant. Elle ne
qualifie pas les modèles en général. La grille séparée est pour une analyse
ultérieure. Le flux longitudinal L ne crée ni juge, ni score global.

L’entrée est un unique message utilisateur, sans historique, instruction
système, outils ni consultation documentaire externe demandée. Il contient
exclusivement [le ticket](sources/ticket.txt) et les pièces
[P1](sources/P1.txt), [P2](sources/P2.txt), [P3](sources/P3.txt),
[P4](sources/P4.txt) et [P5](sources/P5.txt). Le fichier
[assemblé](sentinelles/inc-042-v1-fr.txt) fait foi, en UTF-8 et LF.
La reproductibilité est contrôlée par empreinte. Les pièces et les
paramètres ne changent pas en cours de campagne. Toute rupture intentionnelle
crée un nouvel identifiant de campagne ou de série et documente le raccord.

Quatre créneaux par jour à 00:00, 06:00, 12:00 et 18:00 UTC. Trois requêtes
indépendantes par série et par créneau. Les quatre séries du catalogue pointent
chacune vers une campagne technique Station, schéma 2, et le même prompt.
Cela représente 12 tentatives prévues par créneau et 48 par jour. Euria a été
retirée du périmètre avant la première collecte, sur accord de Sébastien.

La référence temporelle est le premier créneau UTC effectivement ouvert.
L’échéance est exactement trois mois calendaires après cette date et heure,
borne exclusive. Ouvrir à 00:00 UTC permet d’avoir des journées complètes et
de réutiliser l’archiveur journalier sans créer d’attendus avant le premier
créneau. Une date qui tombe au-delà du dernier jour du mois cible est
ramenée à ce dernier jour. Exemple prévisionnel, sans valeur d’activation :
du 22 décembre 2026 à 00:00 UTC au 22 mars 2027 à 00:00 UTC, soit 90 jours,
360 créneaux, 1 080 appels par série et 4 320 au total. Aucun rattrapage.

## Mesure et provenance

La Station conserve les réponses texte reçues, les dates d’envoi et de
réception, la latence, les paramètres envoyés, les paramètres confirmés si
présents, le modèle demandé et le libellé de modèle retourné s’il existe.
Les libellés de modèle et d’identifiants retournés sont des déclarations
du fournisseur. Ils ne constituent pas une identité indépendante.
Conserver aussi le motif de fin, les erreurs, les jetons et les identifiants.
Les motifs `length` et `max_tokens` signalent notamment une troncature.
Toute valeur absente reste absente. Les continuations et les appels
automatiques de remplacement sont exclus.

Le circuit Station appelle `POST /v1/govern` en mode OBS à partir du texte,
de ses métriques réelles, de la latence et du modèle. La présence de P1–P5
dans le message ne qualifie pas un grounding. Le connecteur Station
utilise un sous-ensemble du contrat et omet `documents` et `rag_context`.
Ce protocole ne revendique donc aucun verdict documentaire. Un refus ou une
absence de mesure reste explicite et ne supprime jamais la réponse.

Le registre actuel conserve le texte, les identifiants Station et ceux des
mesures NeoMundi. Le lanceur du pack ajoute un reçu privé qui associe l’ID
de l’observation au champ `id` du corps et à l’en-tête
`x-request-id` ou `request-id` de la réponse, lorsqu’ils sont présents.
Ils partent uniquement dans l’archive chiffrée. Sans réponse HTTP, le
registre de la Station fait foi pour l’échec ou l’issue incertaine.

## Limites d’exécution

Les paramètres candidats sont dans [services.json](services.json). OpenAI
et Anthropic utilisent la variabilité native. Les adaptateurs et modèles
retenus ne permettent pas d’imposer la même température. Mistral et OVHcloud
utilisent une température de 0,7, sans graine. Les plafonds de sortie sont
5 000, 16 000, 1 800 et 4 096 jetons respectivement. Chez les modèles de
raisonnement, le plafond peut aussi couvrir les jetons internes. Les 350 mots
sont une consigne dans le prompt. Un défaut de complétude est typé, non rejoué.

Une unité ne dispose que d’une tentative de génération. Pour la consommation,
le budget dédié du runner est borné au nombre d’appels du plan. Le compteur
distinct de mesures est borné au même nombre de requêtes. En cas de reprises
de mesure autorisées par le connecteur, elles consomment ce compteur. Cela
peut faire apparaître des mesures manquantes avant la fin. Aucun plafond
monétaire ni rechargement n’est introduit. Un même fichier de dépenses,
une même période et un verrou par campagne garantissent qu’un redémarrage
ne remet pas le compteur à zéro.

La collecte s’arrête à la borne exclusive ou via le fichier d’arrêt du
budget. Les créneaux planifiés mais manqués restent visibles comme attendus
sans observation. Le premier créneau et le cron passent par la même
protection contre les doublons. Les échecs incertains suivent les règles
existantes de Station, avec une seule tentative de génération.

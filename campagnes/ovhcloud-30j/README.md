# NeoMundi Station · Les réponses du chatbot changent-elles ?

[Lire les réponses sur NeoMundi Station](https://station.neomundi.org/observation/) · [English](#english)

Du 13 au 27 décembre 2026 inclus, **7 questions sur 10 ont reçu 14 formulations différentes en 14 jours de contrôle**. Pour les trois autres, on compte quatre textes distincts par question. Une ponctuation différente suffit. Ce calcul ne dit ni si le conseil a changé ni si la réponse est juste.

## Vérifier par soi-même

1. Choisissez une [question](questions.json), puis retrouvez son identifiant dans les [réponses et mesures du 27 décembre inclus](controls.json). Les réponses sont les sorties du chatbot, pas des affirmations validées par l’Observatoire.
2. Comparez deux dates. Le champ response_sha256 porte sur le texte exact décodé en UTF-8, espaces et retours à la ligne compris. Le script recompte les textes distincts, par question et modèle demandé, uniquement sur les séries présentes chaque jour observé.
3. Depuis ce dossier du dépôt, exécutez la commande ci-dessous avec Python 3.9 ou ultérieur. Les [empreintes](SHA256SUMS) contrôlent les fichiers de cette édition. Elles ne certifient ni l’exhaustivité du registre privé ni l’exactitude des réponses.

~~~sh
python verify.py
~~~

[Version quotidienne des mesures et réponses](https://assistant.neomundi.io/static/ovhcloud-30j-controls.json) · [Compteurs séparés des visiteurs](https://assistant.neomundi.io/static/observatoire-ovhcloud-30j.json) · [Projection](project.py) · [Vérification](verify.py)

Pour recalculer la série quotidienne, téléchargez le premier fichier sous le nom daily.json et lancez python verify.py daily.json. Le contrôle des fichiers de référence reste actif. Les nouvelles formulations attendent une revue avant diffusion du texte. Leur empreinte permet de les compter, sans pouvoir vérifier le texte masqué.

## Protocole et limites

[Contrat gelé le 13 décembre](contract.json). Une exécution par jour prévue du 13 décembre 2026 au 11 janvier 2027 inclus. Créneau contractuel à 06 h UTC, démarrage programmé à 06 h 10, publication prévue à 06 h 20. Les horodatages des réponses font foi. Le premier relevé a eu lieu plus tard dans la journée. Quatre questions en français, trois en anglais, trois en espagnol. Un seul modèle demandé, température 0, maximum 1 500 jetons. Les questions sont fixes, les documents accessibles au chatbot peuvent changer.

Le plan initial étudie la disponibilité des mesures, les langues, la latence et la recherche documentaire. Le décompte des formulations est exploratoire. La présente édition ne permet pas de mesurer la pertinence documentaire. Le plan interne contient des informations d’exploitation exclues de la diffusion. Son empreinte figure dans le contrat.

140 réponses de contrôle mesurées. Aucun contrôle enregistré le 14 décembre. Le 23 décembre, dix mesures sont incomplètes. Le score de stabilité reste nul au sens JSON (null), jamais remplacé par zéro. Respecter aggregates_publishable avant tout calcul agrégé de scores. La comparaison des textes utilise uniquement les empreintes des réponses. Les scores ne sont pas recalculés par le script.

Seules les sondes du flux L entrent dans cet export. Les échanges des visiteurs restent privés. Les identifiants internes, les paramètres d’exploitation et le registre partagé ne sont pas diffusés. Il s’agit d’un extrait vérifiable, sans signature indépendante.

## English

[Explore the controls](https://station.neomundi.org/observation/?lang=en) · [Frozen contract](contract.json) · [Questions](questions.json) · [Responses and signals](controls.json) · [Daily data](https://assistant.neomundi.io/static/ovhcloud-30j-controls.json)

Four French, three English and three Spanish prompts are scheduled daily from 13 December 2026 to 11 January 2027. The 06:00 UTC slot runs at 06:10 with publication scheduled at 06:20. Use actual response times. Through 27 December, 140 measured controls span 14 days. No controls on 14 December. Ten missing stability scores on 23 December remain null. Exclude ineligible measurements from score aggregates. Visitor conversations are excluded.

Run python verify.py from this directory to check the snapshot and count distinct UTF-8 response hashes per question and requested model across complete series. Seven of ten questions had a different text every test day. Even punctuation counts. This exploratory comparison establishes neither drift nor accuracy. It does not evaluate retrieval quality. The internal analysis plan is summarized here to exclude operational details.

For the daily export run python verify.py daily.json after downloading it. New texts remain withheld until reviewed. Hashes alone cannot authenticate withheld text, recompute scores or establish completeness of the private ledger.

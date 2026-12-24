# Commencer
[English](START_HERE.md) · [Français](START_HERE.fr.md)

[Station — Observer et expérimenter](README.fr.md) · [Runtime Measurement — Mesurer et intégrer](https://github.com/neomundi-io/neomundi-runtime-measurement/blob/main/README_FR.md) · [Use Cases — Applications, pilotes et preuves](https://github.com/neomundi-io/neomundi-use-cases/blob/main/README_FR.md) · [Créer un compte — ControlTower](https://controltower.neomundi.io/welcome)

Station est l'entrée produit de NeoMundi : un instrument pour observer les réponses de l'IA dans des conditions déclarées et examiner les mesures et preuves associées.

[**Explorer toutes les preuves →**](EVIDENCE.fr.md)

## Choisir son parcours
| Votre objectif | À consulter |
|---|---|
| Comprendre l'instrument | [Présentation de Station](README.fr.md#ce-que-ça-fait-simplement) |
| Examiner les enregistrements | [Schémas JSON publics](schemas/) |
| Comprendre les termes | [Glossaire](GLOSSARY.fr.md) |
| Intégrer l'API de mesure | [Documentation API](https://github.com/neomundi-io/neomundi-runtime-measurement) |
| Utiliser un client ou un connecteur agent | [SDK Python](https://github.com/neomundi-io/neomundi-python-sdk) · [MCP](https://github.com/neomundi-io/neomundi-measurement-mcp) |
| Examiner les méthodes et pilotes antérieurs | [Validation](https://github.com/neomundi-io/neomundi-metrology-validation) · [Cas d'usage](https://github.com/neomundi-io/neomundi-use-cases) |
| Voir les chantiers prévus | [Feuille de route](ROADMAP.fr.md) |
| Discuter de votre pilote | [contact@neomundi.io](mailto:contact@neomundi.io) |

## Ce qui est accessible aujourd'hui
Lire les schémas et la documentation ne demande pas de compte. L'accès à Station hébergée est accordé au cas par cas ; voir les [conditions d'accès](README.fr.md#accès-à-la-station).
Ce dépôt contient les contrats et la documentation publics, pas une implémentation déployable.

## Lire une campagne

Un [protocole](schemas/protocol.schema.json) fixe les questions et les conditions d’une [campagne](schemas/campaign.schema.json). Vérifiez si l’essai interroge un fournisseur en direct, rejoue un corpus figé ou utilise des données synthétiques. Un rejeu peut mesurer à nouveau une réponse existante sans interroger le modèle.

| Enregistrement | Points à contrôler |
| --- | --- |
| [Observation](schemas/observation.schema.json) | Comparez `model_requested` et `model_served`. Si seul le modèle demandé est connu, le modèle utilisé reste inconnu. Consultez les paramètres effectifs, les temps de réponse et l’empreinte de la réponse. |
| [Mesure](schemas/measurement.schema.json) | Comparez la version, la couverture des signaux et le motif d’une mesure dégradée ou absente. Ne regroupez que les essais ayant la même clé de comparabilité. |
| [Évaluation de référence](schemas/reference_evaluation.schema.json) | Vérifiez la version de l’évaluateur avant d’interpréter son verdict. Un signal technique et un verdict de référence répondent à deux questions distinctes. |
| [Preuve](schemas/evidence_record.schema.json) | Remontez la chaîne jusqu’à l’entrée d’origine. Chaque correction désigne l’entrée corrigée. |

Station ne publie aucun score global, ne classe pas les modèles et ne déclare aucune dérive avant la clôture de la période de référence. Une mesure refusée reste visible avec son motif.

### Transmettre les preuves

Le [contrat d’interopérabilité](https://github.com/neomundi-io/neomundi-measurement-interoperability) définit le JSON signé qu’un destinataire peut contrôler de façon autonome. Son schéma exclut les questions, les réponses et les identifiants fournisseur bruts. Les [15 schémas Station](schemas/) décrivent les enregistrements internes. Vérifiez la version et les clés de vérification avant d’accepter un export. [Mode d’emploi du vérificateur](https://github.com/neomundi-io/neomundi-evidence-gateway/blob/main/verifier/README.fr.md) · [Architecture produit en anglais](https://github.com/neomundi-io/.github/blob/main/docs/PRODUCT_ARCHITECTURE.md).

Les contrôles techniques du cas expérimental Q-2 ont réussi avec une attestation Ed25519. Le verdict global reste **PARTIAL**. Le corpus figé est privé. Le [pilote OASSE](https://github.com/neomundi-io/use-case-oasse-runtime-governance) a son propre périmètre et ses propres preuves. Ces cas ne démontrent ni compatibilité universelle ni aptitude à la production.

### Limites d’accès

Prévoyez un registre par usage, un seul titulaire à la fois et un nouvel identifiant après chaque démonstration. L’interface de consultation permet de contrôler un texte déjà détenu par comparaison des empreintes. La lecture du texte brut exige une autorisation distincte.

Pour les mesures directes, le [SDK Python](https://pypi.org/project/neomundi/) est disponible sur PyPI. Vérifiez la version, la licence et les modes pris en charge par chaque client avant de comparer ses résultats à ceux de Station.

## Que deviennent vos données ?
Distinguer quatre flux : exécution de l'IA ; soumission pour mesure ; enregistrements internes ; restitution ou export vers un consommateur. L'interface en lecture seule et l'export d'interopérabilité ne décrivent pas tous les flux internes.
Un champ dans une interface client ne prouve pas son envoi dans tous les modes. Un export sans texte brut ne prouve pas non plus l'absence de traitement du texte en amont.
La revue d'architecture prévue documentera les charges utiles réelles, les destinations et la conservation par mode avant toute affirmation plus générale de confidentialité. Un mode SDK limité aux métriques n'est pas annoncé comme disponible.

## Documentation publique et dossiers pilotes
Glossaire, contrats, limites et guides d'intégration relèvent de la documentation publique.
Données pilotes, identifiants et résultats propres à un destinataire circulent par des canaux contrôlés. Une documentation approfondie sélectionnée peut être partagée sous NDA selon son périmètre ; un NDA ne donne accès ni aux secrets ni aux données d'autres pilotes.

Les études antérieures conservent leur propre provenance. Elles ne prouvent pas que Station a produit leurs résultats.

## Infrastructure et programmes de soutien

La démarche indépendante d'observation et de mesure des IA de NeoMundi bénéficie de soutiens en matière d'infrastructure et de programmes d'accompagnement des startups :

- **[Infomaniak](https://www.infomaniak.com/)** — Partenaire infrastructure soutenant le développement de l'instrument indépendant d'observation des IA de NeoMundi.
- **[OVHcloud Startup Program](https://startup.ovhcloud.com/)** — NeoMundi participe au programme d'accompagnement des startups.
- **[NVIDIA Inception](https://www.nvidia.com/en-us/startups/)** — NeoMundi est membre du programme NVIDIA Inception destiné aux startups innovantes.

Ces relations soutiennent le développement de NeoMundi et n'impliquent ni certification ni approbation de ses résultats scientifiques.

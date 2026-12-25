<div align="center">

[![Français](https://img.shields.io/badge/FR-Fran%C3%A7ais-2563eb?style=flat-square)](README.fr.md) · [![English](https://img.shields.io/badge/EN-English-2563eb?style=flat-square)](README.md)

# NeoMundi Station

Comparez deux essais d’un chatbot. Identifiez les signaux mesurés, les données manquantes et, quand le fournisseur le précise, le modèle qui a répondu.

[![Ouvrir la Station](https://img.shields.io/static/v1?label=Station&message=Ouvrir%20la%20Station&color=0f766e&style=flat)](https://station.neomundi.org/)

[Lire le guide des campagnes](START_HERE.fr.md) · [Consulter les 15 schémas](schemas/) · [Explorer les preuves](EVIDENCE.fr.md)

**[Registre public des campagnes](https://github.com/neomundi-io/neomundi-station-public/tree/archives-publiques-quotidiennes/campagnes)**

</div>

<a id="ce-que-ça-fait-simplement"></a>
<a id="pour-commencer"></a>

## Lire une mesure

Un signal manque. Faut-il afficher zéro dans votre tableau de bord ? Le [schéma de mesure](schemas/measurement.schema.json) permet de faire la distinction.

Exécutez cet exemple dans Python 3 depuis la racine du dépôt cloné. Il lit un fichier public sans demander de clé.

```python
import json
from pathlib import Path

schema = json.loads(Path("schemas/measurement.schema.json").read_bytes())
print(schema["$defs"]["MeasurementStatus"]["enum"])
```

Vous devez obtenir `['measured', 'not_measured', 'degraded']`. Pour les deux derniers états, consultez le motif. Laissez vide la valeur d’un signal absent. Zéro est une valeur mesurée.

## Comment ça fonctionne

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/station-journey-fr-dark.svg">
    <img alt="Parcours Station : définir le protocole et les conditions d'essai, exécuter une campagne, mesurer les signaux et la couverture, examiner les dossiers traçables et les exports." src="assets/station-journey-fr-light.svg" width="100%">
  </picture>
</p>

1. **Fixer les conditions de test.** Versionnez la question et consignez le fournisseur prévu, les paramètres et le nombre de répétitions.
2. **Comparer les essais.** Reliez l’[observation](schemas/observation.schema.json) à la mesure par `observation_id`. Vérifiez le modèle réellement utilisé et la version de mesure avant de comparer les signaux.
3. **Examiner les preuves.** Chaque entrée du registre renvoie à la précédente. Une correction ajoute une entrée. L’évaluation de référence et la décision humaine restent distinctes.

## Expériences

Chaque campagne précise son protocole, son état, son mode d’exécution, sa version de mesure, sa clé de comparabilité et ses limites. Les [pilotes et études historiques](EVIDENCE.fr.md) conservent leur provenance. Ce dépôt décrit les enregistrements. Il ne publie ni résultats de campagne Station ni classement de modèles.

<a id="preuves"></a>
<a id="intégrations"></a>
<a id="conçu-pour-linteropérabilité"></a>

## Documentation

| Votre objectif | Par où commencer |
| --- | --- |
| Comprendre un enregistrement | [Guide des campagnes](START_HERE.fr.md) · [Glossaire](GLOSSARY.fr.md) · [Architecture en anglais](ARCHITECTURE.md) |
| Mesurer depuis votre application | [Essayer 500 observations](https://controltower.neomundi.io/welcome) · [API REST](https://github.com/neomundi-io/neomundi-runtime-measurement/blob/main/README_FR.md) · [Python](https://github.com/neomundi-io/neomundi-python-sdk/blob/main/README_FR.md) · [MCP](https://github.com/neomundi-io/neomundi-measurement-mcp/blob/main/README_FR.md) · [Intégrations](https://github.com/neomundi-io/neomundi-integrations/blob/main/README_FR.md) |
| Contrôler un export signé | [Contrat d’interopérabilité](https://github.com/neomundi-io/neomundi-measurement-interoperability) · [Vérificateur Evidence](https://github.com/neomundi-io/neomundi-evidence-gateway/blob/main/README.fr.md) |
| Suivre le projet | [Feuille de route](ROADMAP.fr.md) · [Archives](ARCHIVES.fr.md) · [Contribuer](CONTRIBUTING.fr.md) |

## Accès à la Station

Ce dépôt publie la documentation et les schémas. Le code de la plateforme hébergée reste privé. L’accès au registre d’un pilote est accordé au cas par cas. Un identifiant de consultation donne accès à tout le registre concerné. Chaque pilote nécessite donc un registre séparé. [Discuter d’un pilote](mailto:contact@neomundi.io).

<a id="confidentialité"></a>
<a id="règlement-ia-européen"></a>
<a id="confiance-conformite-protection-donnees"></a>

## Confiance, conformité et protection des données

Le registre interne conserve les réponses et le contexte de mesure. L’interface de consultation restitue les longueurs et les empreintes. Le [guide des flux de données](START_HERE.fr.md#que-deviennent-vos-données-) distingue la conservation de la restitution. Une mesure ne vaut ni attestation de conformité ni autorisation d’agir.

[Preuves opérationnelles](https://github.com/neomundi-io/ai-act-rgpd) · [Protection des données](https://github.com/neomundi-io/neomundi-io-data-protection) · [Politique de confidentialité](https://neomundi.io/privacy-policy/)

## Intégrations partenaires — pilotes privés

**Hivolvia / Stéphane Lauga — connecteur tiers (pilote privé).** Stéphane Lauga indique avoir développé et livré un connecteur Rust multiplateforme pour la supervision des modèles et services d'IA, adapté à l'API OBS de NeoMundi. L'objectif d'intégration est de rendre les mesures NeoMundi exploitables aux côtés des signaux d'observabilité existants, notamment dans une supervision orientée Prometheus. Il s'agit d'une **réalisation indépendante**, non maintenue par NeoMundi.

**Statut :** développement et échange avec l'API rapportés par l'auteur ; qualification indépendante avec la version actuelle de l'API de mesure, revue de sécurité et accord signé de mise à disposition en pilote **en attente**. Aucun installateur ni code source n'est diffusé ici. La propriété, la maintenance et le support pilote restent chez le développeur. Cette mention ne vaut ni certification d'interopérabilité ni validation de sécurité ou de mise en production. La formulation et l'attribution publiques restent soumises à confirmation définitive.

Voir l'[index des pilotes et cas d'usage](https://github.com/neomundi-io/neomundi-use-cases/blob/main/CATALOG_FR.md#index-des-pilotes).

## Infrastructure et programmes de soutien

Les [partenaires et programmes d’accompagnement](START_HERE.fr.md#infrastructure-et-programmes-de-soutien) soutiennent le développement. Leur participation ne vaut pas validation des résultats.

## Licence

Ce dépôt n’accorde aucune licence de réutilisation, de modification ou de redistribution. Chaque jeu de données conserve sa licence. Aucun contenu de jeu de données tiers n’est publié ici. Consultez les conditions propres à chaque intégration.

## Sécurité

Signalez en privé les vulnérabilités et les erreurs de schéma selon la [procédure de sécurité](SECURITY.md). Ne joignez aucun identifiant ni donnée de pilote.

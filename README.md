<div align="center">

[![English](https://img.shields.io/badge/EN-English-2563eb?style=flat-square)](README.md) · [![Français](https://img.shields.io/badge/FR-Fran%C3%A7ais-2563eb?style=flat-square)](README.fr.md)

# NeoMundi Station

Compare two chatbot runs and see which signals were measured, what was unavailable and, when the provider reports it, which model answered.

[![Open live Station](https://img.shields.io/static/v1?label=Station&message=Open%20live%20Station&color=0f766e&style=flat)](https://station.neomundi.org/)

[Read the campaign guide](START_HERE.md) · [Inspect the 15 schemas](schemas/) · [Explore evidence](EVIDENCE.md)

**[Public campaign register](https://github.com/neomundi-io/neomundi-station-public/tree/archives-publiques-quotidiennes/campagnes)**

</div>

<a id="what-it-does-in-plain-terms"></a>
<a id="getting-started"></a>

## Check a measurement record

If a signal is missing, should your dashboard show zero? The [measurement schema](schemas/measurement.schema.json) gives you a way to tell the difference.

Run this example in Python 3 from the root of a clone. It reads a public file and needs no credentials.

```python
import json
from pathlib import Path

schema = json.loads(Path("schemas/measurement.schema.json").read_bytes())
print(schema["$defs"]["MeasurementStatus"]["enum"])
```

You should see `['measured', 'not_measured', 'degraded']`. For the last two states, look for the reason. Keep a missing signal empty. Zero is a measured value.

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/station-journey-en-dark.svg">
    <img alt="Station observation journey: define protocol and test conditions, run a campaign, measure signals and coverage, review traceable records and exports." src="assets/station-journey-en-light.svg" width="100%">
  </picture>
</p>

1. **Fix the test conditions.** Version the question and record the expected provider, parameters and repetitions.
2. **Compare runs.** Join the [observation](schemas/observation.schema.json) and measurement by `observation_id`. Check the model actually served and the measurement version before comparing signals.
3. **Review the evidence.** The ledger links each entry to the previous one. Corrections add a new entry. Reference evaluation and human decisions remain separate.

## Experiments

A campaign specifies its protocol, status, execution mode, measurement version, comparability key and limits. [Pilots and historical studies](EVIDENCE.md) retain their original provenance. The files in this repository describe records. They do not publish Station campaign results or a model ranking.

<a id="evidence"></a>
<a id="integrations"></a>
<a id="built-for-interoperability"></a>

## Documentation

| Your goal | Start here |
| --- | --- |
| Understand a record | [Campaign guide](START_HERE.md) · [Glossary](GLOSSARY.md) · [Architecture](ARCHITECTURE.md) |
| Measure in your own application | [Try 500 observations](https://controltower.neomundi.io/welcome) · [REST](https://github.com/neomundi-io/neomundi-runtime-measurement) · [Python](https://github.com/neomundi-io/neomundi-python-sdk) · [MCP](https://github.com/neomundi-io/neomundi-measurement-mcp) · [Integrations](https://github.com/neomundi-io/neomundi-integrations) |
| Check a signed export | [Interoperability contract](https://github.com/neomundi-io/neomundi-measurement-interoperability) · [Evidence verifier](https://github.com/neomundi-io/neomundi-evidence-gateway) |
| Follow the project | [Roadmap](ROADMAP.md) · [Archives](ARCHIVES.md) · [Contributing](CONTRIBUTING.md) |

## Access to the Station

This repository publishes documentation and schemas. The hosted implementation is private. Access to a pilot ledger is granted case by case. A consultation credential can read the entire ledger it serves, so pilots need separate ledgers. [Discuss a pilot](mailto:contact@neomundi.io).

<a id="privacy"></a>
<a id="eu-ai-act"></a>
<a id="trust-compliance-data-protection"></a>

## Trust, compliance and data protection

The internal ledger retains responses and measurement context. The read-only interface exposes lengths and fingerprints. The [data flow guide](START_HERE.md#what-happens-to-your-data) explains how storage and disclosure differ. A measurement cannot establish legal compliance or authorise an action.

[Operational evidence](https://github.com/neomundi-io/ai-act-rgpd) · [Data protection](https://github.com/neomundi-io/neomundi-io-data-protection) · [Privacy policy](https://neomundi.io/privacy-policy/)

## Partner integrations — private pilots

**Hivolvia / Stéphane Lauga — third-party connector (private pilot).** Stéphane Lauga reports having developed and delivered a cross-platform Rust connector for AI model and service supervision, adapted to the NeoMundi OBS API. Its intended integration path is to make NeoMundi measurements available alongside existing observability signals, including Prometheus-oriented supervision. This is an **independent partner implementation**, not a NeoMundi-maintained component.

**Status:** implementation and API exchange reported by the developer; independent qualification against the current measurement API, security review and a signed pilot distribution agreement are **pending**. No installers or source code are distributed here. Ownership, maintenance and pilot support remain with the developer. This mention does not certify interoperability, security or production readiness. Partner wording and public attribution remain subject to final confirmation.

See the [pilot/use-case index](https://github.com/neomundi-io/neomundi-use-cases/blob/main/CATALOG.md#pilot-index).

## Infrastructure & Program Support

[Infrastructure and startup programmes](START_HERE.md#infrastructure--program-support) support development. Participation does not imply endorsement of results.

## Licence

No licence grants permission to reuse, modify or redistribute this repository. Datasets retain their own licences. No third-party dataset content is published here. Check each integration's terms separately.

## Security

Report vulnerabilities and schema errors privately using [the security policy](SECURITY.md). Omit credentials and pilot data.

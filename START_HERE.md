# Start here
[English](START_HERE.md) · [Français](START_HERE.fr.md)

[Station — Observe & Experiment](README.md) · [Runtime Measurement — Measure & Integrate](https://github.com/neomundi-io/neomundi-runtime-measurement) · [Use Cases — Applications, Pilots & Evidence](https://github.com/neomundi-io/neomundi-use-cases) · [Create an Account — ControlTower](https://controltower.neomundi.io/welcome)

Station is NeoMundi's product entry point: an instrument for observing AI responses under declared conditions and examining the associated measurements and evidence.

[**Explore all evidence →**](EVIDENCE.md)

## Choose your path
| Your goal | Read next |
|---|---|
| Understand the instrument | [Station overview](README.md#what-it-does-in-plain-terms) |
| Inspect the records | [Public JSON schemas](schemas/) |
| Understand the terms | [Glossary](GLOSSARY.md) |
| Integrate the measurement API | [API documentation](https://github.com/neomundi-io/neomundi-runtime-measurement) |
| Use a client or agent connector | [Python SDK](https://github.com/neomundi-io/neomundi-python-sdk) · [MCP](https://github.com/neomundi-io/neomundi-measurement-mcp) |
| Examine methods and previous pilots | [Validation](https://github.com/neomundi-io/neomundi-metrology-validation) · [Use cases](https://github.com/neomundi-io/neomundi-use-cases) |
| See the planned work | [Roadmap](ROADMAP.md) |
| Discuss your own pilot | [contact@neomundi.io](mailto:contact@neomundi.io) |

## What you can do today
Read the schemas and documentation without an account. Hosted Station access is granted case by case; see [access conditions](README.md#access-to-the-station).
This repository contains the public contracts and documentation, not a deployable implementation.

## Read a campaign

A [protocol](schemas/protocol.schema.json) fixes the questions and conditions for a [campaign](schemas/campaign.schema.json). Check whether the run used a live provider, replayed a frozen corpus or used synthetic data. A replay can measure an existing answer again without contacting a model.

| Record | What to check |
| --- | --- |
| [Observation](schemas/observation.schema.json) | Compare `model_requested` and `model_served`. When only the requested model is known, the served model remains unknown. Review effective parameters, timing and response fingerprint. |
| [Measurement](schemas/measurement.schema.json) | Compare the version, signal coverage and reason for a degraded or missing measurement. Only combine runs with the same comparability key. |
| [Reference evaluation](schemas/reference_evaluation.schema.json) | Check the evaluator version before interpreting the verdict against a reference. A technical signal and a reference verdict answer different questions. |
| [Evidence record](schemas/evidence_record.schema.json) | Follow the chain of records back to the original entry. Corrections refer to the entry they amend. |

Station does not publish an aggregate score, rank models or declare drift before the baseline closes. A refused measurement remains visible with its reason.

### Share evidence

The [interoperability contract](https://github.com/neomundi-io/neomundi-measurement-interoperability) defines the signed JSON a recipient can check independently. Its schema excludes raw prompts, raw responses and raw provider identifiers. The [15 Station schemas](schemas/) describe internal records and serve a different purpose. Check the version and verification keys before accepting an export. [Verifier instructions](https://github.com/neomundi-io/neomundi-evidence-gateway/blob/main/verifier/README.md) · [Product architecture](https://github.com/neomundi-io/.github/blob/main/docs/PRODUCT_ARCHITECTURE.md).

The experimental Q-2 run passed its technical checks with an Ed25519 attestation. Its overall verdict remains **PARTIAL**. The frozen corpus is private. The [OASSE pilot](https://github.com/neomundi-io/use-case-oasse-runtime-governance) has its own scope and evidence. Neither case establishes universal compatibility or production readiness.

### Access boundaries

Use one ledger per purpose, a single credential holder at a time and a new credential after a demonstration. The read-only interface lets a recipient compare fingerprints against text they already hold. Access to raw text requires separate authorisation.

For direct measurements, the [Python SDK](https://pypi.org/project/neomundi/) is published on PyPI. Check each client's own version, licence and supported modes before comparing results with a Station run.

## What happens to your data
Distinguish four flows: AI execution; submission for measurement; internal records; disclosure or export to a consumer. The read-only interface and the interoperability export do not describe every internal flow.
A field in a client interface does not prove that it is sent in every mode. Equally, an export without raw text does not prove that no text is processed upstream.
The planned architecture review will document actual payloads, destinations and retention per mode before making broader privacy claims. A metrics-only SDK mode is not announced as available.

## Public documentation and pilot material
The glossary, contracts, limits and integration guidance belong in public documentation.
Pilot data, credentials and recipient-specific results are shared through controlled channels. Selected deeper documentation may be shared under NDA according to its scope; an NDA is not permission to access secrets or another pilot's data.

Prior studies retain their own provenance. They are not evidence that Station produced those results.

## Infrastructure & Program Support

NeoMundi's independent AI observation and measurement initiative benefits from infrastructure and startup program support:

- **[Infomaniak](https://www.infomaniak.com/)** — Infrastructure partner supporting the development of NeoMundi's independent AI observation instrument.
- **[OVHcloud Startup Program](https://startup.ovhcloud.com/)** — Startup support program participant.
- **[NVIDIA Inception](https://www.nvidia.com/en-us/startups/)** — Member of NVIDIA's program for innovative startups.

These relationships support NeoMundi's development and do not imply certification or endorsement of its scientific results.

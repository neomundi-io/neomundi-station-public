<div align="center">

[![English](https://img.shields.io/badge/EN-English-2563eb?style=flat-square)](README.md) · [![Français](https://img.shields.io/badge/FR-Fran%C3%A7ais-2563eb?style=flat-square)](README.fr.md)

# NeoMundi Station

**One measurement layer.**  
**Multiple use cases.**  
**Multiple infrastructures.**

**From controlled AI observations to verifiable evidence.**

Station complements runtime instrumentation with documented test campaigns and traceable exports that can supply evidence for audit and technical assessment.

### Can you reproduce how your AI behaved under controlled test conditions?

Compare measurements across campaigns to identify behavioral changes and potential drift under documented test conditions. This complements application-level runtime measurement; it does not imply continuous interception of production traffic.

**The problem:** when questions, models and execution conditions are not consistently recorded, AI evaluation results are hard to compare or audit.

**The benefit:** run controlled AI observation campaigns, preserve their conditions and measurements, and export traceable records. Station does not decide conformity.

[Product architecture](https://github.com/neomundi-io/.github/blob/main/docs/PRODUCT_ARCHITECTURE.md) · [Capability audit](https://github.com/neomundi-io/.github/blob/main/docs/V2_FUNCTIONAL_AUDIT_2026-11-15.md) · [All components](https://github.com/orgs/neomundi-io/repositories)

**INSTALL → TRACE → MEASURE → VERIFY → ACT**

[![EU AI Act Evidence Pack](https://img.shields.io/badge/EU_AI_Act-Evidence_Pack_demonstration-D4A545?style=flat-square)](https://neomundi-io.github.io/neomundi-evidence-gateway/demo/)
[![Measurement](https://img.shields.io/badge/Measurement-Measure-2563eb?style=flat-square)](https://github.com/neomundi-io/neomundi-runtime-measurement)
[![Integrations](https://img.shields.io/badge/Integrations-Catalogue-7c3aed?style=flat-square)](https://github.com/neomundi-io/neomundi-integrations)
[![Station](https://img.shields.io/badge/Station-Observe-0f766e?style=flat-square)](https://github.com/neomundi-io/neomundi-station-public)
[![Evidence](https://img.shields.io/badge/Evidence-Verify-D4A545?style=flat-square)](https://github.com/neomundi-io/neomundi-evidence-gateway)
[![Use cases](https://img.shields.io/badge/Use_cases-Explore-64748b?style=flat-square)](https://github.com/neomundi-io/neomundi-use-cases)

**[Open live Station](https://station.neomundi.org/)** · **[Start here](START_HERE.md)** · **[Explore the evidence](EVIDENCE.md)**

[Product architecture](https://github.com/neomundi-io/.github/blob/main/docs/PRODUCT_ARCHITECTURE.md) · [All components](https://github.com/orgs/neomundi-io/repositories)

**[neomundi.org](https://neomundi.org/)** · **[neomundi.io](https://neomundi.io/)**

[Try the measurement API](https://controltower.neomundi.io/welcome)

</div>

---


**Already running LangChain, LiteLLM, MLflow, OpenTelemetry, Langfuse, Google ADK, the OpenAI Agents SDK or the Microsoft Agent Framework?** The observations this page is about can be produced from the hook your framework already gives you — published packages, each with an evidence level computed from a committed proof: **[integration library](https://github.com/neomundi-io/neomundi-integrations)**.
## A reproducible campaign, from protocol to evidence

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/neomundi-io/neomundi-station-public/main/assets/station-journey-en-dark.svg">
    <img alt="Station observation journey: define protocol and test conditions, run a campaign, measure signals and coverage, review traceable records and exports." src="https://raw.githubusercontent.com/neomundi-io/neomundi-station-public/main/assets/station-journey-en-light.svg" width="100%">
  </picture>
</p>

The diagram describes the campaign workflow, not a claim that every experiment has completed or every signal was available. Each published campaign retains its own protocol, results and coverage.

---


## What Station gives your team

- **Reproduce:** versioned questions and declared execution conditions.
- **Compare:** measurements and unavailable states remain explicit across runs.
- **Document:** add-only records, provenance and inspectable exports.

**Who it's for:** AI evaluation and engineering teams, quality leads and pilot programmes that need reproducible campaigns.

**[Open Station](https://station.neomundi.org)** · [How it works](#how-it-works) · [Record schemas](schemas/) · [Discuss a pilot](mailto:contact@neomundi.io)

---

## Built on an architecture you can inspect

Our product promise is backed by documented components, explicit contracts and verifiable
boundaries. Explore how Station works, what it records, and what it does not claim — every
capability carries its state 🟢 🟡 🔴 and its limit.

**[Explore Station Architecture →](ARCHITECTURE.md)**

*Station's own architecture, in eight parts. For the chain as a whole, see the
[NeoMundi product architecture](https://github.com/neomundi-io/.github/blob/main/docs/PRODUCT_ARCHITECTURE.md).*

---

## Station access and documentation

[Live Station](https://station.neomundi.org) · [Start here](START_HERE.md) · [Record schemas](schemas/) · [Evidence and work](EVIDENCE.md) · [Interoperability contract](https://github.com/neomundi-io/neomundi-measurement-interoperability) · [Python SDK on PyPI](https://pypi.org/project/neomundi/) (`pip install neomundi`) · [SDK source](https://github.com/neomundi-io/neomundi-python-sdk) · [MCP](https://github.com/neomundi-io/neomundi-measurement-mcp)

---

## The NeoMundi product chain

**Measurement → Station → Evidence** — three complementary products along that path, one coherent route from measuring AI behaviour to independently checking its technical evidence. The five steps above are the user journey; these three are the components that serve it.

| Step | Product | Purpose |
|---|---|---|
| **1 · Measure** | [Measurement](https://github.com/neomundi-io/neomundi-runtime-measurement) | Capture versioned measurement results, status and evaluator coverage. Access through [REST API](https://github.com/neomundi-io/neomundi-runtime-measurement), [Python SDK](https://github.com/neomundi-io/neomundi-python-sdk) or [MCP](https://github.com/neomundi-io/neomundi-measurement-mcp). |
| **2 · Contextualise** | [Station](https://github.com/neomundi-io/neomundi-station-public) | Organise controlled observations and campaigns, retain provenance and export records. |
| **3 · Verify** | [Evidence](https://github.com/neomundi-io/neomundi-evidence-gateway) | Check archive integrity, trace artefacts and verify signed attestations. [User guide](https://github.com/neomundi-io/neomundi-evidence-gateway/blob/main/verifier/README.md) · [Technical demo](https://github.com/neomundi-io/neomundi-evidence-gateway/blob/main/verifier/README.md#verify-our-figures--the-four-commands). |

**Take the next step:** [Explore Station](https://github.com/neomundi-io/neomundi-station-public) · [Verify with Evidence](https://github.com/neomundi-io/neomundi-evidence-gateway) · [Discuss a pilot](mailto:contact@neomundi.io).

The chain has been exercised on a real experimental Q-2 case with an Ed25519 attestation. Its technical checks passed; the global Q-2 verdict remains **PARTIAL**. The frozen Q-2 corpus is private, not a public demo.

---

## What it does, in plain terms

An AI answers. That answer is usually seen once, in a chat window, and then
it is gone — no one can go back to it, and no one can show it to a third party.

Station closes that gap. It asks the question under **declared conditions**,
**records** the answer exactly as it came, asks the measurement API **what that
answer is worth**, and writes all three into a **ledger that can only be added
to** — each entry sealed to the one before it. Nothing is edited afterwards: a
correction is a new entry that points at the old one.

**Station does not decide anything.** It does not approve, block, filter or
rank. It establishes what happened and what it was worth, and hands that to
the people whose job it is to decide.

And it says when it cannot measure. A result it cannot qualify is recorded as
a **refusal**, not guessed — because a refusal is an honest result and a
plausible number is not.

---

## What it gives you

| You are | What Station gives you |
|---|---|
| **A developer or AI engineer** | **The record contracts, readable right now** — [`schemas/`](schemas/), 15 JSON schemas, no account, no key, nothing to install. They state exactly what gets written down for every answer an AI gives: the model that actually served it, the parameters that took effect, what was measured, and what could not be. If you have ever tried to reconstruct after the fact *what exactly your system answered last Tuesday*, that is the gap these contracts close. |
| **An AI engineer running evaluations** | A shape for the problem you already have: frozen questions, declared conditions, measurements kept **separate** from reference verdicts and both kept separate from your own conclusions. Failed measurements stay visible as refusals instead of silently becoming zeros — which is the usual way an evaluation pipeline starts lying to you. |
| **A researcher** | Versioned, frozen questions; declared execution conditions; the model that **actually** answered recorded next to the one requested; a refusal recorded as a result rather than guessed; and a comparability key that makes it impossible to silently average two different setups into one series. |
| **A company deploying AI** | Something to show a client, an auditor or a board: *this* is what the system answered, under *these* conditions, and *this* is what the answer was worth — evidence that can be checked, rather than a claim that has to be believed. |
| **A pilot team** | A ledger of your own. [Get in touch](https://neomundi.io). |

---

## Built for interoperability

NeoMundi adds a measurement layer to the AI infrastructure you already run.
Measurements leave as **signed, versioned JSON that another system can verify
on its own** — you keep your stack, your policies and your decisions.

| Interface | What it gives you | Status |
|---|---|---|
| **[Interop Contract — RGC](https://github.com/neomundi-io/neomundi-measurement-interoperability)** | A measurement transported to another system as signed, versioned JSON: public schema, public verification keys, a reference consumer, and a live demo. | **Available** |
| **[JSON Schemas](schemas/)** | The 15 record contracts this instrument writes — readable here, no account, nothing to install. | **Available** |
| **[Python SDK](https://github.com/neomundi-io/neomundi-python-sdk)** | Call the measurement API directly, without Station. | **Experimental** |
| **[MCP connector](https://github.com/neomundi-io/neomundi-measurement-mcp)** | One `measure_execution` tool, so an agent can measure what it produced. | **Experimental** |

> **Two contracts, and they are not the same one.** The **Interop Contract**
> describes what leaves NeoMundi toward a third party, signed and verifiable.
> The **JSON Schemas** describe what this instrument writes into its own
> ledger. Reading one does not give you the other.

**The contract is published and live.** Its schema and its public verification
keys are served by the API; the repository carries the versioned schema files —
**v0.1, which the public endpoint serves today, and v0.2** — and a reference
consumer walks the eight steps from receiving a contract to retaining an
auditable receipt.

### Go deeper, in this order

**[Interop Contract](https://github.com/neomundi-io/neomundi-measurement-interoperability)** → **[JSON Schemas](schemas/)** →
**[SDK](https://github.com/neomundi-io/neomundi-python-sdk) · [MCP](https://github.com/neomundi-io/neomundi-measurement-mcp)** → **[Trust, compliance & data protection](#trust-compliance-data-protection)** →
**[Pilots](https://neomundi.io/pilots-use-cases/)** →
**[Evidence](#evidence)**

<a id="privacy"></a>
<a id="eu-ai-act"></a>
<a id="trust-compliance-data-protection"></a>

## Trust, Compliance & Data Protection

Station produces measurements, observations and reviewable evidence: timestamped runtime records, coverage, unavailable states and an add-only ledger whose chain can be checked. These artifacts may help an organization document that behavior was observed and controls were available.

The data boundaries remain distinct:

- Station preserves the answer and measurement context in its internal ledger;
- its read-only interface returns fingerprints and lengths, not raw question or answer text;
- the interoperability contract excludes raw prompts, raw model responses and raw provider identifiers by schema design;
- restricted disclosure does not prove that raw text was never transmitted, processed or stored upstream; evaluator destinations and retention depend on the deployment.

This evidence can support governance or compliance work, but Station does not perform a conformity assessment, issue a certification or provide a legal verdict. A measurement is not an authorization: reference evaluation, policy and human decision remain separate.

- [**AI Act & GDPR — Operational Evidence**](https://github.com/neomundi-io/ai-act-rgpd)
- [**Data Protection & Confidentiality**](https://github.com/neomundi-io/neomundi-io-data-protection)
- [Published privacy policy](https://neomundi.io/privacy-policy/)

The explicit anchors above preserve earlier links to [Privacy](#privacy) and [EU AI Act](#eu-ai-act).

### What this does not establish

The limits worth knowing, in one place:

- **No universal compatibility.** There is no universal adapter and no plug-in
  for a given platform. Interoperability goes through the contract, and an
  architecture has to be able to consume it.
- **No certified compliance.** NeoMundi produces evidence; it does not
  determine whether an AI system is legally compliant, and performs neither
  conformity assessment nor certification.
- **The SDK and the MCP connector are experimental.** The SDK targets a
  measurement version older than the one this instrument audits: mixing results
  from both into one series would break the comparability rule. The SDK is not
  published to a package index; the MCP connector's transport is validated, its
  measurement contract is not yet validated in production.
- **A published pilot is a pilot.** [NeoMundi × OASSE](https://github.com/neomundi-io/use-case-oasse-runtime-governance) carries its own
  public evidence and states plainly what it does *not* establish — neither
  production readiness nor universal interoperability.

---

## How it works

| AI RESPONSE | OBSERVATION | MEASUREMENT | EVIDENCE | HUMAN DECISION |
|---|---|---|---|---|
| AI answers | Record what happened | Evaluate available signals | Preserve verifiable proof | Human interprets |

| Step | What happens |
|---|---|
| **1 — AI** | A versioned, frozen question is put to a real model, under conditions written down in advance. |
| **2 — Observation** | The answer is recorded as it came, together with its fingerprint, its timing, and the model that **actually** served it — not merely the one asked for. |
| **3 — Measurement** | The measurement API is asked what it makes of that text. The signals it returns, the coverage it had, and the signals it could **not** measure are all recorded. |
| **4 — Proof** | Each step writes its own entry into an add-only ledger, sealed to the previous one. Any alteration breaks the seal and is detected. |
| **5 — Human decision** | What the result *means* is a judgement, and it stays with people. Station supplies the evidence; it never supplies the verdict. |

### Four things kept apart, always

**What the model answered** · **what the measurement says about it** ·
**whether it was right against a reference** · **what a human concludes.**

Blurring them is how you get clean-looking numbers that mean nothing. Station
keeps them in separate records, by design.

---

## Explore

| | |
|---|---|
| 🛰 **Live Station** | **<https://station.neomundi.org>** — the single instance. See [Access](#access-to-the-station). |
| 🧪 **Experiments** | [What an experiment will carry](#experiments), and why none is published yet. |
| 🔒 **Evidence** | [What is recorded, and what is withheld](#evidence). |
| 📘 **Documentation** | [The record contracts](#documentation) — 15 JSON schemas, readable now. |
| 🐍 **SDK** | [neomundi-python-sdk](https://github.com/neomundi-io/neomundi-python-sdk) — call measurement directly. Experimental; see [Integrations](#integrations). |
| 🔌 **MCP** | [neomundi-measurement-mcp](https://github.com/neomundi-io/neomundi-measurement-mcp) — one tool, for an agent. Experimental; see [Integrations](#integrations). |
| 🤝 **Pilots** | [neomundi.io](https://neomundi.io) — get in touch. |

---

## Experiments

An **experiment** is a question asked repeatedly under fixed conditions, so
that something can be established rather than asserted.

Station is **being prepared for public launch**, and experiments will be
**added here progressively, each one only after it has been validated.**

**Nothing is published here yet, and that is deliberate.** When an entry
appears, it will carry, in the same place:

- its **protocol** — the question, the conditions, the repetitions;
- its **status** — prepared, running, or closed;
- its **execution regime** — a live provider call, a replay of a frozen
  corpus, or a synthetic run;
- its **measurement version** and its **comparability key**;
- and **what it does not show** — plainly, in the same entry.

**No result, no rate and no series is published in this repository today.**
A number without its provenance is not a measurement, so it waits.

---

## Evidence

[**Explore pilots, Observatory work, methods and historical evidence →**](EVIDENCE.md)

This section describes Station's ledger. The library above indexes earlier evidence and its limits; those results are not relabelled as Station results.

The ledger is **add-only and sealed entry to entry**: each record carries the
fingerprint of the one before it. Nothing is modified or deleted; a correction
is a new record referencing the old.

**What is recorded:** the question's fingerprint, the answer and its
fingerprint, the model actually served and how that was attested, the
parameters sent and the ones that took effect, timings, the measured signals
and their values, the coverage, the signals that could **not** be measured and
why, and — where a reference exists — the reference verdict with the version
of the evaluator that produced it.

**What the read-only API withholds:** questions and answers themselves are
never returned. You get their fingerprints and lengths. You can **verify** a
text you already hold; you cannot **discover** one you do not. There is no
policy stating who may read raw content — and the absence of a policy is not a
permission.

**An unmeasured signal stays empty.** It is never turned into a zero. A
declared zero is a real measurement, and treating an outage as a perfect score
is exactly the failure this rule prevents.

**What Station will never produce:** a single composite score, a ranking of
models, or a drift declared before the baseline it set itself has closed.
Those are rules of the instrument, not editorial caution.

---

## Documentation

[**Start here →**](START_HERE.md) · [Architecture](ARCHITECTURE.md) · [Glossary](GLOSSARY.md) · [Roadmap](ROADMAP.md)


**Available now — the record contracts.** [`schemas/`](schemas/) carries the
**15 JSON Schema documents** that define every entry the ledger accepts:
observation, measurement, measurement disclosure, evidence record, reference
evaluation, replay provenance, run, campaign, panel, protocol, prompt version,
provider profile, dataset manifest, item reference, item exclusion.

They are **contracts, not results.** They state what the instrument is
*required* to write down — which is the part anyone has to be able to check
before trusting a single number that comes out of it. Read them and you will
see, among other things, that the model actually served is recorded next to
the one requested, that an unmeasured signal stays empty, and that a
measurement which cannot be qualified is written as a refusal with its reason.

**Selected documentation will follow** — the measurement contract, what the
API refuses to return, and the method — reviewed piece by piece before it is
published here.

---

## Getting started

There is **no repository to clone and nothing to install here**: the
implementation is private, and this repository is the public surface of a
single hosted instrument.

**Start with the contracts.** [`schemas/`](schemas/) — 15 JSON schemas, no
account, no key, nothing to install. It is the fastest way to judge whether
this instrument records what you would need it to record, and it is the one
thing here you can check for yourself, today, in full.

Then: **the Station itself** at **<https://station.neomundi.org>** — see
[Access](#access-to-the-station). And for work on your own material,
[get in touch](https://neomundi.io).

### Integrations

The SDK, the MCP connector and the interoperability contract are described
together under **[Built for interoperability](#built-for-interoperability)**,
with their status and their limits.

**Neither the SDK nor the MCP connector grants you a licence.** The MCP
connector has no licence file at all; the SDK carries a notice stating that the
choice has not been made. See [Licence](#licence).

---

## Access to the Station

**<https://station.neomundi.org>** is the single instance. There is one
Station, one address, and this repository is not a second one.

**It is being prepared for public launch, and access today is granted case by
case.** The reason is written down rather than hidden: the instance holds a
**single consultation credential with no per-client separation**, so whoever
holds it can read the whole ledger being served. Handing it out freely would
be handing out everything at once. Until per-client authorisation is designed
and tested, access is deliberately narrow — one holder at a time, a separate
ledger per use, and a new credential after any demonstration.

**So there is no open demonstration data today.** The contracts in
[`schemas/`](schemas/) are what you can inspect without asking anyone. For
work on your own material, [get in touch](https://neomundi.io).

---

## Partner integrations — private pilots

**Hivolvia / Stéphane Lauga — third-party connector (private pilot).** Stéphane Lauga reports having developed and delivered a cross-platform Rust connector for AI model and service supervision, adapted to the NeoMundi OBS API. Its intended integration path is to make NeoMundi measurements available alongside existing observability signals, including Prometheus-oriented supervision. This is an **independent partner implementation**, not a NeoMundi-maintained component.

**Status:** implementation and API exchange reported by the developer; independent qualification against the current measurement API, security review and a signed pilot distribution agreement are **pending**. No installers or source code are distributed here. Ownership, maintenance and pilot support remain with the developer. This mention does not certify interoperability, security or production readiness. Partner wording and public attribution remain subject to final confirmation.

See the [pilot/use-case index](https://github.com/neomundi-io/neomundi-use-cases/blob/main/CATALOG.md#pilot-index).

## Infrastructure & Program Support

NeoMundi's independent AI observation and measurement initiative benefits from infrastructure and startup program support:

- **[Infomaniak](https://www.infomaniak.com/)** — Infrastructure partner supporting the development of NeoMundi's independent AI observation instrument.
- **[OVHcloud Startup Program](https://startup.ovhcloud.com/)** — Startup support program participant.
- **[NVIDIA Inception](https://www.nvidia.com/en-us/startups/)** — Member of NVIDIA's program for innovative startups.

These relationships support NeoMundi's development and do not imply certification or endorsement of its scientific results.

## Licence

**No licence is declared on this repository, and that is a decision rather
than an oversight.**

A public repository without a licence file is **all rights reserved** by
default: you may read it and discuss it, and no right to copy, modify or
redistribute is granted. Concretely, today: reading and discussing — yes;
reuse in another project, redistribution, or derived work — no.

Choosing a licence is a decision still to be taken, and it does not belong to
this file. The same applies to the SDK and the MCP connector: neither grants
one either.

**Datasets keep their own licences**, declared when they are imported and
carried by their manifests — and **no third-party dataset content is published
here.**

---

## Security

Report privately: GitHub's private advisory on this repository, or the address
named in [`SECURITY.md`](SECURITY.md). **Never a public issue for a
vulnerability.**

`SECURITY.md` also names what counts as one — including a schema here that
would describe the ledger wrongly. Someone verifying a proof relies on these
contracts; if they misdescribe, the verification is worth nothing.

---

## What this repository is — and what it is not

**It is** the public surface of one hosted instrument: its contracts, its
rules, and the way in.

**It is not** the implementation — no source, no tests, no deployment, nothing
that can be installed or run. **It is not** a second Station. **It is not** a
publication of results: nothing measured is published here yet, and when it
is, each figure will carry its provenance or it will not appear. **It is not**
open source. And **it is not** a benchmark, a leaderboard or a drift detector
— the instrument is built to refuse all three.

### Contributing

There is no code here to patch. What is useful is a **schema that
misdescribes what the ledger records**, a measurement that does not measure
what it claims, or a statement in this repository that nothing establishes.
See [`CONTRIBUTING.md`](CONTRIBUTING.md) — and note that no licence covers a
contribution today, so open an issue before investing time.

---

*Station observes, measures, and keeps. It ranks no models, publishes no single
score, and declares no drift before the baseline it set itself has closed.
Those are rules, not stylistic caution.*

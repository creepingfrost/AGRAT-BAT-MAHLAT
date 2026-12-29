# AGRAT – Intelligence Engine

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Module: Intelligence" src="https://img.shields.io/badge/Module-Intelligence-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Mode: Local first" src="https://img.shields.io/badge/Mode-Local_first-0e8a70?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Acquisition](acquisition-engine.md) · [Correlation](correlation-engine.md) · [🇨🇿 Čeština](../cs/intelligence-engine.md)</p>

<p align="center"><b>Architecture decisions:</b> [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Version:** 0.1  
**Status:** DRAFT – logical design  
**Primary responsibility:** ingestion, normalization, enrichment, and assessment of threat intelligence and digital artifacts

## 1. Purpose

The Intelligence Engine transforms authorized sources, imported threat-intelligence packages, and analytical artifacts into consistent, versioned, and traceable records. It is not an autonomous decision authority: it produces material whose origin, method, and limitations must remain visible to the analyst.

The engine operates locally in accordance with ADR-002. Network retrieval and automatic upload of case data are not part of the baseline operating model.

## 2. Responsibilities

- import approved local files and CTI packages;
- parse and normalize supported artifacts;
- extract indicators and technical characteristics;
- map known techniques and behavior to reference taxonomies such as MITRE ATT&CK;
- compare data against local IOC, CVE, and other versioned sources;
- create analytical findings with provenance and verification state;
- provide structured outputs to the Correlation Engine.

Unauthorized data acquisition, remote device compromise, automatic exploit execution, and treating an indicator match alone as proof of compromise are out of scope.

## 3. Logical processing flow

```mermaid
flowchart TD
    SRC[Authorized source / local import] --> VALID[Input and format validation]
    VALID --> PARSE[Artifact-specific parser]
    PARSE --> NORM[Normalization and typing]
    NORM --> ENRICH[Local CTI and reference data]
    ENRICH --> FIND[Analytical findings]
    FIND --> PROV[Provenance and limitations]
    PROV --> STORE[Evidence / metadata in SQLite]
    STORE --> CORR[Correlation Engine]
```

Every step must be reproducible. A parser must not silently alter original content; the original evidence remains under Evidence Management, while normalized values are derived records.

## 4. Inputs and outputs

| Input | Examples | Output |
|---|---|---|
| Mobile artifacts | system and application exports, diagnostic files | typed events and artifacts |
| Threat intelligence | local IOC, CVE catalogs, STIX/TAXII exports acquired externally | versioned indicators and context |
| Reference data | vendor, model, OS version, known components | normalized characteristics |
| Parser results | extracted strings, metadata, timestamps | findings linked to their source |

Support for a specific format must be declared by parser version. An unknown format is rejected or retained as an unprocessed input with an explicit label; it must not be interpreted by guesswork.

## 5. Provenance and reproducibility

Every derived record must carry or reference:
- source evidence and case identifiers;
- parser identity, parser version, and output schema version;
- processing time and run identity;
- reference data and its version;
- processing parameters and any errors;
- limitations, ambiguities, and verification state.

Re-running the same parser version against the same input should be comparable. A parser change must not overwrite an older analytical result; it creates a new versioned derivation.

## 6. Assessment and uncertainty

The engine distinguishes an observed value, a normalized value, a match against a reference indicator, and an analytical interpretation. These categories must not be collapsed into a single “malware” or “compromised” flag.

A finding must state what was actually observed, which rule or reference source was used, which data is missing, and what cannot be inferred. An IOC or CVE match alone does not prove exploitation or compromise of a specific device.

## 7. Offline knowledge updates

In accordance with the local operating model, CTI and reference data updates are performed through controlled import. A package must include its source, release date, version, integrity check, and scope description. Import must not automatically contact a remote service or upload case data.

Signatures, cryptographic profile, exact package format, and source trust process remain open decisions.

## 8. Security and isolation

Input files and CTI packages are untrusted data. Parsers must run with restricted permissions and resource limits, and must not execute embedded code. Malformed or maliciously crafted input must not compromise the case database or other modules.

The specific process isolation and sandbox model will be addressed in a separate ADR.

## 9. Open decisions

- prioritized parser and supported-format list;
- normalized artifact schema and versioning;
- exact CTI import and source-verification model;
- parser isolation, resource limits, and failure recovery;
- deduplication and conflict-resolution rules;
- analytical rule catalog and its testing strategy.

## 10. Status

DRAFT 0.1. This document defines the responsibilities and security boundaries of the Intelligence Engine. It does not define the final API, schema, or specific parser implementations.


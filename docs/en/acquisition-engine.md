# AGRAT – Acquisition Engine
<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/acquisition-engine.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---


**Version:** 0.1  
**Status:** DRAFT – logical design  
**Requirements:** R-001, R-002, R-003, R-006  
**Dependencies:** ADR-001, ADR-002, ADR-003

## 1. Purpose

The acquisition engine coordinates authorized data acquisition from supported mobile devices and approved import sources. Its purpose is not to bypass device protections, but to discover available capabilities, verify authorization, and safely pass acquired data to Evidence Management.

## 2. Baseline rules

- Acquisition takes place only within an active case and documented authority.
- Every method must document its purpose, required permissions, source, limitations, and expected output.
- Root, jailbreak, bootloader unlocking, custom firmware, and modification of protected system components are not permitted.
- ADB / USB debugging and a companion application are optional and must not be prerequisites for baseline analysis.
- An unavailable capability is recorded as unavailable; a successful result must never be simulated.
- The engine must not execute exploits or active testing against a device under investigation.

## 3. Logical workflow

```mermaid
flowchart TD
    REQUEST[Acquisition request] --> CASE[Validate case and scope]
    CASE --> AUTH[Authorization check]
    AUTH --> CAP[Device and capability discovery]
    CAP --> PLAN[Plan permitted methods]
    PLAN --> EXEC[Controlled execution]
    EXEC --> RESULT{Outcome}
    RESULT -->|data acquired| INGEST[Transfer to Evidence Management]
    RESULT -->|partial result| PARTIAL[Record limitations and coverage]
    RESULT -->|denied / unavailable| DENY[Record reason]
    INGEST --> AUDIT[Acquisition audit]
    PARTIAL --> AUDIT
    DENY --> AUDIT
```

## 4. Capability detection

Before selecting a method, the engine discovers available information such as platform, model, OS version, build, security patch level, available interfaces, user permissions, and adapter capabilities. Each capability must include a state and discovery source.

Recommended states: AVAILABLE, UNAVAILABLE, REQUIRES_PERMISSION, UNSUPPORTED, and UNKNOWN. UNKNOWN must never be interpreted as AVAILABLE.

## 5. Adapters

| Adapter | Technology | Boundary |
|---|---|---|
| Android | Kotlin, only for required native APIs | standard authorized Android APIs; no root or protected-system modification |
| iOS | Swift, only for required native APIs | available official interfaces and authorized exports; no jailbreak |
| File / diagnostic import | Python | explicit source selection, format validation, and provenance |

Exact supported OS versions, protocols, and methods remain open decisions.

## 6. Acquisition record

Each run must record at least the case ID, source identity, adapter identity and version, start and end times, selected method, permissions and their origin, outcome, limitations, error states, and references to created evidence records.

Partial or interrupted runs must explicitly identify the coverage of acquired data. Acquisition metadata must not contain unnecessary copies of sensitive content.

## 7. Security controls

The Policy Enforcement Core must check scope before every sensitive operation, not only when a case is opened. A change of device, method, permission, or target source requires reevaluation. If the check cannot be completed, the operation stops.

## 8. Open questions

- exact list of supported devices and OS versions;
- precise Android/iOS adapter contracts;
- process isolation for parsers and adapters;
- size limits, timeouts, retries, and interrupted-run recovery;
- operator and legal workflow for documenting authority.

## 9. Status

DRAFT 0.1. This document defines logical behavior and security boundaries, not implementation APIs.


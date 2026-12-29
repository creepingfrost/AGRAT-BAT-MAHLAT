# AGRAT – System Architecture
<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile: Android + iOS" src="https://img.shields.io/badge/Mobile-Android_%2B_iOS-3a7d44?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Product scope](product-scope.md) · [Components](system-components.md) · [🇨🇿 Čeština](../cs/architecture.md)</p>

<p align="center"><b>Architecture decisions:</b> [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Version:** 0.1  
**Status:** DRAFT – logical design  
**Scope:** Windows desktop application, Android/iOS mobile adapters, and local data layer  
**Normative inputs:** ADR-001 through ADR-004; ADR-005 remains PROPOSED

## 1. Purpose and boundaries

This document describes AGRAT's logical architecture and component boundaries. It does not define internal APIs, the physical database schema, a specific IPC protocol, application packaging, or distribution mechanisms that have not yet been approved. These choices require separate ADRs.

The approved technology decisions are: Python 3.13+ as the primary application and analytical core; PySide6/Qt for the Windows GUI; Typer + Rich for the CLI; SQLite as the local data container; Pydantic for validation; Cryptography for cryptographic operations; and Kotlin/Swift only for purpose-specific mobile adapters.

## 2. Architectural principles

- **Local-first:** normal workflows operate without cloud services or remote servers.
- **Shared core:** GUI and CLI call the same application services; presentation layers do not duplicate analytical logic.
- **Least privilege:** each acquisition capability is enabled only with the minimum required permissions and a documented scope.
- **Evidence before inference:** original evidence is separated from normalized data, analytical findings, and hypotheses.
- **Provenance by design:** every transformation and analytical relationship must have a traceable origin.
- **Capability-aware:** capabilities are discovered for the specific device, OS, version, and permissions; universal access is never assumed.
- **Fail closed:** if authorization or a security precondition cannot be verified, the protected operation does not run.

## 3. System context

```mermaid
flowchart TB
    Operator[Operator / analyst] --> GUI[Windows GUI · PySide6]
    Operator --> CLI[CLI · Typer + Rich]
    GUI --> APP[Application services · Python]
    CLI --> APP
    APP --> POLICY[Policy Enforcement Core]
    APP --> ACQ[Acquisition Orchestrator]
    APP --> ANALYSIS[Analytical Services]
    APP --> EVIDENCE[Evidence Management]
    ACQ --> ANDROID[Android adapter · Kotlin]
    ACQ --> IOS[iOS adapter · Swift]
    ACQ --> IMPORT[Authorized file / diagnostic imports]
    ANALYSIS --> TI[Threat Intelligence]
    ANALYSIS --> CORR[Correlation & Timeline]
    APP --> DB[(SQLite · case container)]
    EVIDENCE --> DB
    ANALYSIS --> DB
    POLICY --> AUDIT[Audit records]
    AUDIT --> DB
```

The diagram describes logical relationships, not an approved process protocol or concrete interface.

## 4. Components and responsibilities

| Component | Responsibility | Must not |
|---|---|---|
| Presentation Layer | GUI, CLI, visualization, user input | bypass application services or perform acquisition itself |
| Application Core | cases, task lifecycle, orchestration, configuration | duplicate analytics in GUI/CLI |
| Policy Enforcement Core | authorization, scope, capability checks, mode separation | authorize an operation based only on a UI toggle |
| Acquisition Adapters | acquire available data through permitted interfaces | use root, jailbreak, covert surveillance, or unauthorized access |
| Evidence Management | ingest, original preservation, working copies, chain of custody | overwrite original evidence with analytical output |
| Artifact Analysis | parse and normalize artifacts | present a derived value as an original record |
| [Intelligence Engine](intelligence-engine.md) | local CTI/CVE data, rules, and indicators | automatically attack a target device |
| [Correlation Engine](correlation-engine.md) | relationships, timelines, hypotheses, and provenance | equate correlation with causation or identity |
| Reporting | reproducible reports and analysis limitations | conceal unknown or unconfirmed results |

## 5. Primary data flow

```mermaid
sequenceDiagram
    actor Analyst
    participant UI as GUI / CLI
    participant App as Application Core
    participant Policy as Policy Core
    participant Adapter as Acquisition Adapter
    participant Evidence as Evidence Manager
    participant Analysis as Analysis Services
    participant DB as SQLite
    Analyst->>UI: Create case and request acquisition
    UI->>App: Validated request
    App->>Policy: Check authorization, scope, and capabilities
    Policy-->>App: Allow / deny + reason
    App->>Adapter: Run only the permitted acquisition
    Adapter-->>Evidence: Acquired data + provenance metadata
    Evidence->>DB: Store original and acquisition record
    Evidence-->>Analysis: Provide working copy / controlled input
    Analysis->>DB: Store findings and source references
    App-->>UI: Status, limitations, and result
    UI-->>Analyst: Reviewable output
```

Every step must be auditable. A denied acquisition must not create a record that appears to represent successfully acquired evidence.

## 6. Data and evidence boundaries

ADR-004 approves storing original evidence files as BLOBs directly in SQLite. After ingestion, an original is immutable to normal analytical operations. Analysis uses a separately recorded working copy linked to the source evidence and its creation history.

ADR-005 is not approved as a whole. The selected direction includes hybrid event-attribute representation, internal integer IDs plus external UUIDs, and a graph layer over SQLite. Final tables, indexes, JSON schemas, and graph implementation remain open.

## 7. Error and uncertainty states

Components must distinguish at least: success, partial result, policy denied, capability unavailable, insufficient permissions, source error, integrity error, and unknown state. Unavailable data must not be converted into an empty or secure value.

## 8. Open decisions

- internal application-service APIs and module contracts;
- process isolation and analytical module execution;
- IPC boundaries between the Python core and native adapters;
- database schema and migrations under ADR-005;
- encryption, key management, backup, and recovery;
- distribution, signing, and updates;
- exact supported Android and iOS versions.

## 9. Document status

DRAFT 0.1. This document describes the logical architecture and must not be treated as an approved implementation specification.

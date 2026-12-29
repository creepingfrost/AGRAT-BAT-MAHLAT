# AGRAT – System Components

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Project home](../../README.en.md) · [Product scope](product-scope.md) · [System components](system-components.md) · [🇨🇿 Česká verze](../cs/system-components.md)

**Architecture decisions:** [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Version:** 0.6  
**Status:** DRAFT – logical design with the technology foundation approved in ADR-003  
**Based on:** Product Scope 0.2, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005

## 1. Purpose

This document describes AGRAT's logical components, responsibilities, boundaries, and relationships. The approved technology foundation is defined in ADR-003. Specific internal APIs, database schema, protocols, and implementation details remain subject to subsequent decisions.

## 2. Target Environments

### 2.1 Windows Desktop Application

AGRAT will be a fully local Windows desktop application with two interfaces:

- **GUI:** PySide6 / Qt – case management, workflow configuration, findings visualization, timelines, evidence management, and reports.
- **CLI:** Typer + Rich – automation, batch operations, scripting, exports, and reproducible tasks.

Both interfaces will use shared application services and an analytical core implemented primarily in Python. Neither the GUI nor the CLI may contain a separate copy of analytical logic.

### 2.2 Mobile Adapters

Android and iOS will be served by separate platform adapters:

- **Android:** Kotlin.
- **iOS:** Swift.

Native languages will be used only where required APIs, permissions, or system capabilities are not available from Python. An adapter may expose only capabilities that are available and authorized on the specific device and OS version.

The system must not assume identical capabilities across all devices. Mobile adapters must not take over general analytical logic that belongs in the shared core.

## 3. Approved Technology Foundation

As defined by ADR-003:

- **Python 3.13+:** primary language of the application and analytical core.
- **PySide6 / Qt:** Windows GUI.
- **Typer + Rich:** CLI.
- **SQLite:** local database for cases, metadata, events, and correlation relationships.
- **Pydantic:** validation of data structures, configurations, and exchange formats.
- **Cryptography:** cryptographic operations required for integrity and data protection.
- **Kotlin:** purpose-specific native adapter for Android.
- **Swift:** purpose-specific native adapter for iOS.

C, C#, .NET, TypeScript, Mojo, and Nim are not part of the approved technology foundation. Library and version selection is subject to review of provenance, maintenance, licensing, vulnerabilities, and compatibility.

## 4. Logical Components

### 4.1 Presentation Layer

Provides the GUI and CLI entry points. It displays task status, cases, and analytical outputs. It does not perform direct acquisition or independent analysis.

### 4.2 Application Core

Coordinates cases, tasks, and communication between modules. It provides input and output validation, configuration management, task lifecycle management, and consistent error states.

### 4.3 Policy Enforcement Core

Enforces permissions, permitted operation scope, approved acquisition methods, and separation between investigative operations and laboratory research. Security rules must be enforced in the core, not only in the GUI.

### 4.4 Device Intelligence Engine

Builds a technical device profile from available information, such as manufacturer, model, OS, security update version, security properties, available interfaces, and acquisition capabilities.

Each data point must include its source, acquisition method, observation time, and availability state.

### 4.5 Mobile Acquisition Engine

Coordinates authorized data acquisition through Android and iOS adapters. It must record the method, permissions, time, outcome, limitations, and errors.

Acquisition outcomes must distinguish at least complete, partial, failed, and unavailable acquisition. Unavailability must not be interpreted as the absence of artifacts.

Standard workflows do not assume rooting, jailbreaking, bootloader unlocking, or modification of protected system components.

### 4.6 Intelligence Engine

Processes authorized artifacts and locally imported threat-intelligence sources. It is responsible for input validation, parsing, normalization, enrichment, analytical findings, and their provenance. The detailed logical design is documented in [Intelligence Engine](intelligence-engine.md).

Specialized analytical modules include:
- Bluetooth Intelligence;
- Location Intelligence;
- Telecom Metadata Analysis;
- Artifact Analysis;
- Vulnerability Intelligence;
- Spyware Detection.

Each module must define its data inputs and outputs, supported formats, required capabilities, limitations, rule version, and result reproducibility method. CTI import is performed through controlled local packages; automatic network retrieval and uploading case data are not part of baseline operation.

### 4.7 Correlation Engine

Connects normalized events, entities, artifacts, and analytical findings from multiple sources. It is responsible for candidate relationships, temporal correlations, contradictions, deduplication, and traceable relationship explanations. The detailed logical design is documented in [Correlation Engine](correlation-engine.md).

Every derived relationship must preserve references to input artifacts, the linking rule or method, provenance, and verification state. Correlation alone is not proof of a person's identity, device ownership, or physical presence at a location.

#### 4.7.1 Graph Relationship Layer

The graph layer is a logical representation of relationships over authoritative records in SQLite. Nodes reference entities, events, evidence, and analytical findings through stable UUIDs. Typed edges preserve relationship semantics, provenance, temporal validity, and derivation method. Every analytical edge carries a multi-level assessment: confirmed, strongly supported, probable, weak, or refuted. An assessment must be supported by rationale, sources, contradictions, and review history; an automated module must not mark a relationship as confirmed by itself.

The GUI will provide an interactive relationship explorer inspired by Obsidian: expanding neighboring nodes, filtering by relationship type and assessment level, and navigation between the graph, timeline, and evidence detail. Levels must be distinguishable by more than color alone. Refuted relationships remain preserved for audit. The graph is an analytical projection; visual proximity, the number of neighboring nodes, and path length are not proof of causation, identity, or ownership. Detailed assessment rules are defined in [ADR-005](decisions/ADR-005-data-model.md).

### 4.8 Timeline Engine

Normalizes events into a common timeline. It preserves the original timestamp, original time zone, normalized value, precision, source, and any temporal uncertainty.

### 4.9 Evidence Management

Manages original data, working copies, cryptographic hashes, provenance, audit events, and chain of custody. Under ADR-004, both metadata and binary contents of original evidence and working copies are stored as records in the local SQLite database; a separate external evidence file store is not AGRAT's primary storage.

Original evidence content is immutable with respect to ordinary analytical operations after ingestion. Analytical modules operate only on separate, recorded working copies. Every working copy must be traceably linked to its source evidence, with its creation method and timestamp recorded.

When storing binary content, Evidence Management must coordinate BLOB data and related metadata writes within a SQLite transaction. Large files must use streamed or incremental processing; the entire content must not be loaded into memory without a justified need. An acquisition error or interruption must not create a record that appears to represent fully ingested evidence.

The specific table schema, separation of original and working-copy records, BLOB API, size limits, and backup/recovery strategy remain open.

### 4.10 Reporting Engine

Produces reports that separate facts, analytical interpretations, and conclusions. Reports identify sources, methods, timestamps, confidence, limitations, and unavailable data.

### 4.11 Research Laboratory

A separate environment for authorized vulnerability research. It must have its own authorization, target-scope restrictions, execution isolation, and audit trail. It must not provide a path for running exploits against devices under investigation.

## 5. Data Layer

SQLite is the approved local database for structured operational and analytical data as well as binary evidence file contents. Under ADR-004, original evidence and working copies are stored as BLOBs directly in SQLite; the database is the primary case data container. Pydantic validates data structures at module boundaries and during import/export.

The approved choice of BLOB storage in SQLite does not mean that the specific schema has already been designed. Tables, relationships, indexing, migrations, size rules, and the lifecycle of BLOB records will be addressed separately. Large evidence files require a design for incremental reads and writes and validation of their impact on memory, performance, WAL, checkpointing, backup, and recovery.

Original evidence content and working copies must remain logically and access-control separated. Cryptographic operations use the Cryptography library, but the specific algorithm policy and key management require a separate decision.

## 6. Logical Workflow

1. The user creates a case.
2. The Application Core and Policy Enforcement validate authorization and scope.
3. Device Intelligence identifies available technical information.
4. The Acquisition Engine evaluates supported and authorized methods.
5. Acquired data is transferred to Evidence Management; binary content and related metadata are stored transactionally in SQLite, and integrity is verified.
6. Analytical modules process working copies.
7. The Correlation Engine links relevant findings.
8. The Timeline Engine creates a temporal reconstruction.
9. The Reporting Engine prepares the output.
10. Audit and evidence records remain part of the case.

## 7. Fundamental Boundaries

- The GUI and CLI access functionality through a shared application interface.
- Acquisition and analytical operations are subject to Policy Enforcement.
- Original evidence is separated from working copies in SQLite at the data-model and access-control levels.
- Evidence metadata and binary contents are stored in SQLite in accordance with ADR-004.
- Every module output must be traceable and versioned.
- An unknown or unavailable state must not automatically be treated as secure.
- Laboratory research is separated from investigative cases.
- Mobile adapters expose only approved native capabilities and do not take over general analytical logic.

## 8. Open Technical Decisions

- Database schema, migrations, indexing, retention, and BLOB record lifecycle.
- Incremental BLOB I/O, backup, recovery, WAL, and large-database handling strategy.
- Internal APIs and communication model between the application core and mobile adapters.
- Analytical module isolation and execution.
- Encryption, key management, backup, and recovery.
- Application distribution, updates, and signing.
- Specific Android and iOS acquisition adapters and their capabilities.
- Runtime and dependency pinning, build, and release process.

## 9. Status

DRAFT 0.6. The logical design is aligned with the technology foundation approved in ADR-003 and the evidence storage decision in ADR-004. Remaining implementation details are subject to separate decisions.

# AGRAT – Open Technical Decision Register

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Register: Open decisions" src="https://img.shields.io/badge/Register-Open_decisions-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Implementation roadmap](implementation-roadmap.md) · [🇨🇿 Čeština](../cs/decision-backlog.md)</p>

---

**Version:** 0.1 · **Status:** living register · **Purpose:** prevent undecided technical choices from accidentally becoming implementation facts.

## How to use this register

Each item is either an approved decision or an open question. An open question must not be treated as decided based on an assistant recommendation, a documentation example, or a technical preference that the user has not confirmed. Once decided, an ADR is created or updated in both Czech and English.

## Approved decisions

| ADR | Decision | Status |
|---|---|---|
| ADR-001 | Android + iOS; Windows desktop with GUI and CLI | APPROVED |
| ADR-002 | Fully local operation with no mandatory cloud | APPROVED |
| ADR-003 | Python 3.13+, PySide6, Typer/Rich, SQLite, Pydantic, Cryptography, Kotlin, Swift | APPROVED |
| ADR-004 | Metadata and evidence BLOBs stored in SQLite | APPROVED |

## Open decisions – ordered by dependency

| ID | Topic | Status | Blocks |
|---|---|---|---|
| ADR-005 | Complete data model; relationship uncertainty; final logical entities | PROPOSED | final schema and correlation implementation |
| ADR-006 | Application process model, internal API, and IPC | OPEN | stable GUI/CLI and module contracts |
| ADR-007 | Physical SQLite schema, migrations, indexes, WAL, and transactions | OPEN | production persistence |
| ADR-008 | Hash algorithm and evidence manifest | OPEN | production evidence integrity |
| ADR-009 | Encryption and key management | OPEN | production storage of sensitive cases |
| ADR-010 | Backup, recovery, RPO/RTO, retention, and export | OPEN | production operation and recovery |
| ADR-011 | Roles, permissions, and legal authorization context | OPEN | production acquisition |
| ADR-012 | Module sandbox, signing, and capability model | OPEN | execution of untrusted/extensible modules |
| ADR-013 | Android/iOS minimum versions and initial capability set | OPEN | concrete mobile acquisition adapters |
| ADR-014 | Windows packaging, code signing, offline update, and distribution | OPEN | release distribution |

## Unresolved part of ADR-005

The user has selected hybrid event attributes, internal INTEGER IDs plus external UUIDs, and a graph layer over SQLite. The remaining question is how uncertain relationships should be classified in the graph:

1. display confirmed relationships only;
2. display confirmed and suspected relationships with distinct visual styles;
3. use multi-level assessments such as confirmed, strongly supported, probable, weak, and refuted, with explanation and provenance.

This decision has not been made. ADR-005 therefore remains PROPOSED. A recommendation in a prior discussion is not approval.

## What can be prepared before all ADRs are closed

Safe prototyping can use synthetic data for the Python package structure, lint/type-check/test harness, domain types, DTOs, CLI design, and a basic GUI shell. Such work must not create a production evidence store, perform mobile acquisition, or claim final cryptographic protection.

## Change rule

Every ADR must contain context, options, advantages/disadvantages, decision, consequences, status, and links to related documents. Approval of one choice does not automatically approve dependent choices. Czech and English versions are updated together.

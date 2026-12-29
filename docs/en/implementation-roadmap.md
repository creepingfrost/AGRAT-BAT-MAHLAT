# AGRAT – Implementation Roadmap and Entry Criteria

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [🇨🇿 Čeština](../cs/implementation-roadmap.md)</p>

---

**Version:** 0.1 · **Status:** DRAFT – implementation plan · **Scope:** documentation deliverable, not confirmation of production readiness

## 1. Purpose

Translate the approved architectural foundation into controlled implementation stages. The existence of documentation must not be confused with completed implementation, testing, or security validation.

## 2. Preconditions for implementation

Before production development, at least the following must be resolved:
- ADR-005: complete logical data model and uncertainty treatment for relationships;
- ADR for application process model and internal API/IPC;
- ADR for concrete database schema, migrations, indexes, and transaction rules;
- ADR for hashing, encryption, and key management;
- ADR for backup, recovery, retention, and export;
- ADR for authorization model, sandbox, and module signing;
- ADR for platform scope and the first Android/iOS capability set;
- ADR for build, signing, and distribution.

Non-blocking documentation and prototype work may proceed earlier if it uses synthetic data and cannot create a false impression of production security.

## 3. Recommended stages

| Stage | Deliverable | Dependencies / exit criteria |
|---|---|---|
| 0 – Foundation closure | closed ADR baseline | major choices approved; no unresolved security contradictions |
| 1 – Repository & quality baseline | Python project structure, lint, type checks, test runner, CI | reproducible environment and dependency controls |
| 2 – Domain and contracts | domain types, UUIDs, DTOs, error model, service ports | contract tests and versioning |
| 3 – Persistence foundation | SQLite schema, migrations, transactions, case isolation | migration/rollback tests and referential integrity |
| 4 – Evidence core | BLOB ingestion, sealing, working copies, chain of custody | interrupted-ingest, digest-mismatch, and recovery tests |
| 5 – Policy and audit core | authorization, scope, mode separation, audit | negative bypass tests and fail-closed behavior |
| 6 – Desktop shell | PySide6 GUI, Typer CLI over shared services | use-case parity tests |
| 7 – Artifact & intelligence | parser framework, normalization, CTI/CVE import | provenance, schema validation, false-positive tests |
| 8 – Correlation & graph | typed edges, uncertainty, timeline, graph queries | reproducible correlations and explanations |
| 9 – Mobile adapters | Android/Kotlin and iOS/Swift capabilities | real-device and permission test matrix |
| 10 – Backup & release | backup, recovery, signing, offline distribution | successful restore and release gates |
| 11 – Hardening | fuzzing, threat review, performance, usability | critical findings resolved and limitations documented |

## 4. Recommended first coding order

The first implementation iteration should be non-invasive and focused on verifiable foundations:
1. repository, package structure, development environment configuration, and automated tests;
2. domain types and validation without access to real devices;
3. SQLite bootstrap and migrations using synthetic data;
4. audit model and policy interface with default-deny behavior;
5. evidence ingestion using synthetic files, without pretending final cryptographic protection exists;
6. CLI use cases, followed by GUI over the same application services.

Production ingestion of real evidence must not begin before the cryptographic profile, schema, and recovery procedures are approved.

## 5. Quality gates

Every stage must have:
- explicit scope and non-goals;
- accepted and rejected input data;
- unit/integration/contract tests;
- security and privacy review;
- updated Czech and English documentation;
- known limitations and open ADR list;
- verifiable artifacts and reproducible test commands.

## 6. Definition of Ready for the first implementation sprint

A sprint may begin once its specific scope, technical choices required by its tasks, acceptance tests, and safe synthetic datasets are approved. Not every product detail must be closed in advance, but unresolved critical security or data decisions must not be implemented as if they were settled.

## 7. What this plan does not promise

This plan does not set a release date, team size, budget, coverage of all devices, or guaranteed availability of Android/iOS data. Mobile artifact availability depends on platform APIs, permissions, OS version, and the specific device model.

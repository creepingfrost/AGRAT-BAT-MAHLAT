# AGRAT – Application Services and Internal Contracts

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [🇨🇿 Čeština](../cs/application-services.md)</p>

---

**Version:** 0.1 · **Status:** DRAFT – logical specification · **Dependencies:** ADR-001 through ADR-005

## 1. Purpose and scope

This document defines the logical boundaries of the AGRAT application core and the contracts between the GUI, CLI, application services, policy layer, acquisition adapters, analytical modules, and storage. It does not select an IPC protocol, network transport, or final Python package layout. The GUI and CLI are entry-point adapters over one shared application core.

## 2. Baseline rules

- The presentation layer must not contain domain rules, direct SQL, or acquisition logic.
- Every operation passes through an application service and the applicable policy checks.
- Services accept validated input DTOs and return versioned output DTOs.
- Domain errors remain stable and independent of GUI/CLI; presentation layers only translate them into usable messages.
- Long-running jobs are identifiable, safely interruptible where possible, and auditable.
- Transaction boundaries represent consistent case-state changes; external operations must not be presented as part of a SQLite transaction.

## 3. Logical layers

| Layer | Responsibility | Forbidden shortcuts |
|---|---|---|
| GUI / CLI | input, presentation, interaction | SQL, direct adapter invocation |
| Application Services | use cases, orchestration, transaction coordination | bypassing policy |
| Domain | entities, value objects, invariants | dependency on Qt or Typer |
| Policy Enforcement | authorization, scope, capability, and mode | implicit approval |
| Ports | abstract contracts for DB, adapters, clock, and files | hidden global dependencies |
| Adapters | concrete port implementations | independent domain logic |
| Persistence | SQLite repositories and transactions | direct access from UI |

## 4. Operation types

A **Command** changes state: create a case, register a source, start acquisition, ingest evidence, create a working copy, run analysis, or export a report. A command must have a clear purpose, request identifier, actor, case context, and authorization context.

A **Query** only reads: display a case, search evidence, load a timeline, or explore the graph. A query must not silently change data, start acquisition, or create analytical findings.

A **Job** represents a long-running operation. It has a stable ID, type, state, start/end times, progress, result, limitations, error, and audit link. Recommended states: QUEUED, VALIDATING, RUNNING, PAUSED, COMPLETED, PARTIAL, FAILED, CANCELLED, REJECTED. Transitions must be explicit; PARTIAL is not synonymous with COMPLETED.

## 5. Minimum request contract

Each command carries: `request_id`, `schema_version`, `actor_id`, `case_uuid` (when case-scoped), `issued_at`, `operation`, `parameters`, and an authorization reference. Time and actor values must not be trusted merely because the UI supplied them; the core verifies them or derives them from trusted context.

A result carries: `request_id`, `status`, `result`, `warnings`, `limitations`, `audit_reference`, and optionally `job_id`. Missing data is represented explicitly, not as a misleading zero or empty success.

## 6. Error classification

| Code family | Meaning | Example |
|---|---|---|
| VALIDATION | invalid input | malformed UUID or unsupported schema |
| AUTHORIZATION | operation is not permitted | missing authority or scope |
| CAPABILITY | device/method does not provide the function | API unavailable |
| CONFLICT | state changed concurrently | evidence already sealed |
| INTEGRITY | integrity failure | digest mismatch |
| STORAGE | SQLite or capacity failure | transaction not committed |
| ADAPTER | platform adapter failure | communication interrupted |
| ANALYSIS | parser/rule failure | unsupported artifact |
| INTERNAL | unexpected failure | unclassified exception |

An error shown to an ordinary operator must not expose secrets, sensitive evidence content, or internal stack traces. Detailed diagnostics belong in a protected, redacted diagnostic record.

## 7. Transactions, retries, and idempotency

- Define every command as idempotent or explicitly non-idempotent.
- Retrying a request must not create duplicate ingestion or execute a sensitive operation twice.
- Use an idempotency key bound to the operation and case; its scope and retention belong to schema design.
- SQLite transactions protect local changes. Device, external-media, or export operations require their own state machine and compensation procedure; they cannot be made atomic by a database transaction.
- After a process crash, the system must distinguish an unfinished operation from a successfully completed one.

## 8. Contract versioning

Every internal public contract has a schema version. Backward-compatible changes may increment a minor version; removing or changing the meaning of a field requires a major version and migration plan. Unknown major versions are rejected safely. Event JSON attributes follow the versioned schemas described by ADR-005.

## 9. Open decisions

Separate ADRs must determine whether GUI/CLI share a process or communicate through local IPC; the serialization format; concurrency and job-queue model; API compatibility policy; and the exact job interruption/recovery model. Until then, these contracts are a logical design, not an implementation API.

# AGRAT – Evidence Management
<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/evidence-management.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---


**Version:** 0.1  
**Status:** DRAFT – logical design  
**Approved decision:** ADR-004 – SQLite BLOB storage  
**Related:** ADR-002, ADR-003, ADR-005; R-001 through R-004

## 1. Purpose

Evidence Management controls ingestion, integrity, provenance, working copies, audit history, and governed access to evidence data. Its core rule is that the original remains separate from all subsequent analytical transformations.

## 2. Approved storage model

Under ADR-004, SQLite is the single primary case data container. Structured metadata and binary evidence content are stored in the database; original content is stored as BLOBs. This document does not introduce a parallel primary file store.

Implications:
- the database may become very large, and operations must account for BLOB size;
- large objects must be read and written in a streamed or incremental manner;
- metadata and BLOB ingestion must be coordinated so that an apparently complete evidence record cannot exist without complete content;
- backup, recovery, export, integrity verification, and maintenance operate on the complete database container;
- WAL, checkpointing, filesystem limits, and concurrent access require separate validation.

## 3. Evidence lifecycle

```mermaid
stateDiagram-v2
    [*] --> PendingIngest
    PendingIngest --> Ingesting
    Ingesting --> IntegrityVerified
    Ingesting --> Incomplete
    IntegrityVerified --> SealedOriginal
    SealedOriginal --> WorkingCopyCreated
    WorkingCopyCreated --> Analyzed
    Analyzed --> Reported
    Incomplete --> Quarantined
    SealedOriginal --> Exported
    Reported --> Exported
```

These states are conceptual and must be refined during schema design. Transition to SealedOriginal is permitted only after the write is complete and integrity has been verified under an approved profile. Interrupted ingestion remains Incomplete and must not be presented as a valid original.

## 4. Original and derived objects

| Object | Rule |
|---|---|
| Original evidence | Immutable to normal analytical operations after ingestion |
| Working copy | Separately recorded and linked to its original |
| Normalized data | Derived output with parser version and method |
| Analytical finding | Interpretation with provenance and verification state |
| Report | Reproducible output with references to supporting material and limitations |

A transformation never overwrites the original. Every working copy and derived artifact records its source, creation time, tool and version, transformation parameters, and verification result.

## 5. Ingestion and integrity

Ingestion must be interruption-safe. The system distinguishes source acceptance, write start, write completion, integrity verification, and final evidence sealing. Failure at any stage must be recorded and must not create a false completion state.

The specific hash algorithm, hash calculation order, signatures, encryption, and key management have not been approved. Documentation must not imply that a specific cryptographic profile already exists.

## 6. Provenance and chain of custody

Every evidence record must be traceable to its case, source device or import, acquisition run and method, operator or process, acquisition time and context, integrity checks and their results, and all working copies, parsers, analysis runs, and exports derived from it.

Audit history must be append-oriented rather than silently overwritten. Metadata corrections must preserve the change history and previous value.

## 7. Export and sharing

Export must be explicit, audited, and limited to selected case items. An exported package must carry a manifest, identifiers, provenance, integrity information under the approved profile, and a description of limitations. Automatic evidence uploads to external services are prohibited. The exact exchange format remains open.

## 8. Performance, backup, and recovery

The design must later validate database size and behavior with large BLOBs, streamed reads and writes, memory limits, transaction boundaries, crash recovery, WAL and checkpointing, backup consistency, verified restoration, and export of large cases.

Specific strategies and limits will be approved separately; this document does not pre-empt those decisions.

## 9. Open decisions

Hash algorithm and profile, database encryption, key management, metadata schema, BLOB limits, SQLite pragmas, backup, recovery, retention, and export format.

## 10. Status

DRAFT 0.1. Storing original evidence as SQLite BLOBs is approved in ADR-004; this chapter describes the logical lifecycle and unresolved implementation details.


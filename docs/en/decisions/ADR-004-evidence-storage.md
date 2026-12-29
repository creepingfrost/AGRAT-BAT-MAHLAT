# ADR-004 – Database Layer and Evidence File Storage

<p align="center"><img src="../../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Decision: Approved" src="https://img.shields.io/badge/Decision-Approved-2ea44f?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Project home](../../../README.en.md) · [Product scope](../product-scope.md) · [System components](../system-components.md) · [🇨🇿 Česká verze](../../cs/decisions/ADR-004-evidence-storage.md)

**Architecture decisions:** [ADR-001](ADR-001-platform-strategy.md) · [ADR-002](ADR-002-deployment-model.md) · [ADR-003](ADR-003-technology-foundation.md) · [ADR-004](ADR-004-evidence-storage.md) · [ADR-005](ADR-005-data-model.md)</p>

---

**Status:** APPROVED  
**Proposal date:** 2026-12-29  
**Scope:** relationship between the SQLite database and storage for original evidence files and working copies

## Context

ADR-002 approved fully local AGRAT operation. ADR-003 approved SQLite as the local database for cases, metadata, events, and correlation relationships. These decisions do not determine whether evidence files themselves should be stored in the database, in a conventional directory structure, or in a separate object store on the local filesystem.

AGRAT must preserve the separation between original evidence and working copies, traceability, integrity, and chain of custody. The database and file store must be capable of being backed up and restored as a consistent whole.

## Options Considered

### A – SQLite + Conventional Case Directory Structure

- Metadata, events, and references are stored in SQLite.
- Original evidence files and working copies are stored as ordinary files in each case's directories.
- The database stores a relative path, size, acquisition time, provenance, and integrity hash for each file.

**Advantages**
- simple implementation and easy manual inspection of files;
- natural handling of large files;
- database remains relatively small.

**Disadvantages**
- file names and paths can change;
- duplicate files consume additional storage;
- renames, moves, and inconsistencies between the database and filesystem must be carefully controlled.

### B – SQLite + Case-Scoped Content-Addressed Evidence Store

- SQLite stores metadata, provenance, events, relationships, and references to objects.
- Original evidence files are stored as objects in a separate local store scoped to an individual case.
- An object's identifier is derived from a cryptographic hash of its content; the original filename and other metadata are stored separately in the database.
- Original objects are treated as immutable after ingestion. Analysis operates on separate working copies.
- Deduplication is limited to a single case; objects are not shared across different cases.

**Advantages**
- an object's content has a stable identifier independent of its original name or path;
- integrity can be verified and duplicate content can be detected within a case;
- separation of originals and working copies is clearer;
- the database remains smaller while the file store handles large binary objects.

**Disadvantages**
- more complex safe-write and crash-recovery process;
- orphaned objects and database references to missing files must be handled;
- object names are not directly human-readable;
- normal operations must be prevented from overwriting original objects.

### C – Store Evidence Files as BLOBs Directly in SQLite

- Both metadata and binary evidence file contents are stored in the database.
- The database becomes the single primary data container for a case.

**Advantages**
- database transactions can coordinate metadata and binary content;
- transferring a single database file is simpler;
- one database backup mechanism covers the stored content.

**Disadvantages**
- the database can grow to very large sizes quickly;
- backup, recovery, and maintenance can become more demanding;
- handling large binary files may degrade database operational characteristics;
- direct access to original files outside the database is less natural.

## Approved Decision

**Option C – storing evidence files as BLOBs directly in SQLite – is approved.**

SQLite will be the single primary case data container for both structured metadata and binary evidence file contents. Evidence records, provenance, metadata, audit events, and binary content will be managed within AGRAT's database model. The specific tables, relationships, and schema remain subject to a separate design.

Original evidence content must be logically and access-control separated from working copies. Once ingested, an original must not be modified by ordinary analytical operations; analysis operates on a separately recorded working copy. Each copy must retain its relationship to the source evidence and its creation history.

**Rationale**
- metadata and binary content can be committed through SQLite's transaction mechanism;
- a single database container simplifies case transfer, management, and coordinated backups;
- there is no separate synchronization problem between database references and an external file store;
- centralized access control for evidence is simpler than combining a database with freely accessible files.

**Accepted trade-offs and operational implications**
- the database may become very large, and its growth must be monitored;
- backup, recovery, export, and maintenance must account for the volume of BLOB data;
- large objects must use streamed or incremental reads and writes to avoid loading entire files into memory unnecessarily;
- transactional writes must atomically coordinate metadata and binary content; a failed acquisition must not leave evidence appearing complete;
- the operational design must evaluate the effects of the selected SQLite mode, especially WAL, checkpointing, filesystem limits, and concurrent reads/writes.

This decision does not define the specific SQLite schema or BLOB implementation API. Those details will be designed and validated separately.

## Questions Outside the Scope of This ADR

This ADR does not determine:
- the specific hashing algorithm or its potential future replacement;
- storage encryption, per-object encryption, or key management;
- exact directories and naming conventions;
- database schema and migration mechanism;
- retention, backup, and recovery rules;
- case export and transfer rules.

These areas will be addressed separately.

## Status

**APPROVED** – option C was explicitly selected by the user on 2026-12-29. Options A and B were not selected.

# ADR-004 – Database Layer and Evidence File Storage

**Status:** PROPOSED  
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

## Preliminary Recommendation

The recommended option for discussion is **B – SQLite + case-scoped content-addressed evidence store**.

This option best matches the requirements for separating original evidence from working copies, integrity verification, and handling large files. Limiting deduplication to a single case also reduces the risk of unintentionally revealing relationships between different cases.

Implementation would need to safely coordinate the object write and the database record. The design must account for a temporary file, content verification, atomic completion of the file write, consistency checks, and recovery after an application crash. The filesystem and SQLite do not share a single transaction.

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

This proposal is awaiting the user's decision. None of options A, B, or C has been approved yet.

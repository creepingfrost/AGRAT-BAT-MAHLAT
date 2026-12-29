# AGRAT – Evidence Integrity and Cryptographic Design

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [🇨🇿 Čeština](../cs/evidence-integrity.md)</p>

---

**Version:** 0.1 · **Status:** DRAFT – cryptographic design · **Dependencies:** ADR-002, ADR-003, ADR-004

## 1. Goal

Provide verifiable integrity for original evidence, traceable provenance, and strict separation between originals, working copies, and analytical outputs. This document does not yet select a hash algorithm, encryption profile, or key-management design.

## 2. Trust model

AGRAT distinguishes:
1. **Content identity** – whether two byte sequences are identical.
2. **Integrity over time** – whether content matches a value computed at ingestion or during later verification.
3. **Provenance** – who acquired the content, when, how, and from which source.
4. **Source authenticity** – whether the origin and trustworthiness of the source device or export can be established.

A hash alone does not prove source authenticity, lawful acquisition, or the truth of an interpretation.

## 3. Ingestion and sealing the original

During ingestion, the system must:
- create a source, actor, case, method, time, and tool record;
- stream content into a transactionally coordinated BLOB write;
- compute a digest over the precisely defined byte content;
- record size, content-detected type, original filename as untrusted metadata, and any limitations;
- verify write completion and the ability to read the content back;
- transition evidence to sealed only after successful verification;
- retain interrupted ingestion as incomplete/failed and never present it as a complete original.

Hashing must be streamed. The system must not require loading an entire large file into memory.

## 4. Original, working copies, and transformations

The original BLOB is immutable to normal operations. Analysis uses a separate working copy or controlled read-only stream. Every copy/transformation records its parent evidence, purpose, tool and version, parameters, time, input and output digests, and validation result. A parser must never write back to the original.

## 5. Chain of custody

The chain of custody records every transfer, access, export, integrity check, and state change. Each record contains actor, time, action, reason, object reference, and outcome. Corrections are made through a new corrective event; historical records are not deleted or overwritten.

## 6. Cryptographic profiles – open choices

Separate ADRs must select:
- hash algorithm and any multi-digest strategy;
- canonical manifest format and serialization;
- database/evidence BLOB encryption and temporary-data protection;
- key generation/derivation, storage, rotation, and recovery;
- optional digital signatures for manifests and audit checkpoints;
- compatibility rules when a cryptographic profile changes.

Hashing for change detection, authenticated encryption for confidentiality/integrity of encrypted data, and digital signatures for key-holder verification must not be conflated.

## 7. Threat boundaries

The design must account for malformed or malicious imports, process crashes, power loss, media corruption, OS compromise, local administrators, system-clock manipulation, and key loss. A local application cannot independently guarantee integrity against a fully compromised host OS or an administrator with complete privileges; these limitations must be disclosed in reports.

## 8. Acceptance conditions

- Changing a single byte after sealing produces a detectable mismatch.
- Incomplete ingestion cannot reach the sealed state.
- Every working copy references its original and records the transformation.
- Exports include a manifest and integrity information under the approved profile.
- Integrity verification is reproducible and audited.
- Key loss or unavailability is an explicit state, not a silent downgrade.

## 9. Open decision

ADRs for hashing, encryption, and key management must be approved before implementing a production Evidence Integrity module.

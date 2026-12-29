# AGRAT – Backup and Recovery

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [🇨🇿 Čeština](../cs/backup-recovery.md)</p>

---

**Version:** 0.1 · **Status:** DRAFT – operational specification · **Dependencies:** ADR-002, ADR-004

## 1. Purpose

Define a safe backup and recovery design for the local SQLite database containing both metadata and evidence BLOBs. A backup must preserve transactional consistency, evidence integrity, audit history, and record relationships.

## 2. Baseline principles

- Backups are local or stored on explicitly approved offline media; automatic cloud upload is prohibited.
- Copying a live database file without SQLite coordination is not an acceptable procedure.
- A backup must contain a consistent database state, including BLOB content and metadata.
- Backup and recovery operations are audited.
- A backup is not verified until integrity checks and a restore test have completed.
- Backup media must be protected against unauthorized reading, modification, and loss.

## 3. Backup workflow

1. Verify operator authority, case state, and available capacity.
2. Inspect SQLite state, including WAL and active transactions.
3. Use an SQLite mechanism for a consistent backup; copying a live database file directly is prohibited.
4. Write to a temporary destination, flush, and verify readability.
5. Create a manifest: backup ID, source container, time, AGRAT version, DB schema, size, cryptographic profile, and verification state.
6. Verify database consistency and evidence-object integrity.
7. Atomically finalize the backup and record an audit event.
8. A failed or interrupted backup remains marked incomplete and must not replace the last valid backup.

## 4. Recovery

Recovery takes place into a new destination, not by overwriting the only available copy. Before exposure:
- verify the backup artifact's manifest, origin, and integrity;
- verify supported schema version and availability of required keys;
- run SQLite integrity checks and application-level referential checks;
- verify evidence digests and original/working-copy relationships;
- run migrations only on the recovery working copy and preserve the original backup artifact;
- record the outcome and any limitations.

If verification fails, recovery is marked FAILED/QUARANTINED and the database is not presented as a valid case.

## 5. WAL and operational consistency

WAL, checkpointing, journal mode, concurrent reads/writes, and safe shutdown must be validated through dedicated tests. The backup procedure must use supported SQLite APIs and respect active transactions. Specific pragmas and checkpoint policy remain open.

## 6. Retention and media protection

Retention periods, copy counts, media rotation, physical storage, and disposal procedures must be defined by operational policy. Backup deletion must not be inferred automatically from case deletion. Media containing evidence must be encrypted under the cryptographic profile that has not yet been approved, and access must be audited.

## 7. Recovery objectives

RPO and RTO have not been set. Their values depend on BLOB volume, local storage capacity, backup frequency, and operator requirements. They must be selected before production deployment and verified through measurement, not estimation.

## 8. Acceptance conditions

- A backup taken during active operation is consistent and recoverable.
- An interrupted backup never replaces the last valid backup.
- Recovery takes place in a separate destination.
- A restored case passes database, reference, and evidence checks.
- Key loss, missing WAL, or a damaged BLOB produces an explicit error.
- Restore testing is repeatable and audited.

## 9. Open decisions

ADRs must determine backup strategy, RPO/RTO, retention, supported offline media, encryption and key management, export/archive, and secure deletion procedures.

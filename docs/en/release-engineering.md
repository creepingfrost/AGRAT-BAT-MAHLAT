# AGRAT – Build, Signing, and Distribution

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [🇨🇿 Čeština](../cs/release-engineering.md)</p>

---

**Version:** 0.1 · **Status:** DRAFT – release specification · **Dependencies:** ADR-002, ADR-003

## 1. Goal

Define a reproducible and controlled build process for the Windows desktop application and any mobile adapters. This document does not select a packager, installer technology, or certificate authority.

## 2. Build principles

- Builds must be reproducible from versioned source code and declared dependencies.
- Every release has a unique version, commit, dependency inventory, and build metadata.
- Dependencies are installed from trusted sources and their versions are locked.
- Release artifacts are created separately from the development environment and must not contain secret keys, test data, or local evidence.
- The build pipeline must not access case databases automatically.
- A release must not be marked verified without successful tests and artifact inspection.

## 3. Windows desktop

The primary distribution is a Windows desktop application with a PySide6 GUI and Typer/Rich CLI over a shared Python core. Installation must:
- identify version, publisher, and required permissions;
- install only declared components;
- separate application binaries from user case data;
- support safe update and uninstall without automatically deleting cases;
- create no hidden services, persistence, or network listeners without separate approval.

## 4. Signing and integrity

Signing keys must be separate from the source repository and ordinary development environment. Access is restricted and audited. Every distributed artifact must have a verifiable signature or approved integrity manifest. Invalid signatures, digest mismatches, or unknown publishers result in rejection of installation/update.

The specific code-signing certificate, key store, timestamping, and key-recovery process remain open choices.

## 5. Updates and offline mode

Baseline operation remains offline. An update may be downloaded separately and manually imported as a verified package. An automatic updater or direct network download is not approved without a separate ADR. Before update, verify signature, digest, version, schema compatibility, and recoverability. An update must not migrate the only production database copy without a backup.

## 6. Versioning and compatibility

A release identifies application version, API contract versions, database schema, parsers, rules, and cryptographic profile. Compatibility is evaluated explicitly. An unsupported migration must be rejected without data damage. Application downgrade must not be allowed if it would cause an irreversible database change.

## 7. Release gates

Before release:
- code review and a clean release commit;
- unit, integration, security, and evidence-integrity tests;
- dependency and license review;
- install, update, uninstall, and recovery tests;
- signature and digest verification;
- confirmation that the package contains no secrets or case data;
- release notes with limitations and known issues.

## 8. Open decisions

ADRs must determine packager/installer, Windows and mobile signing, offline update workflow, distribution channel, supported Windows versions, rollback strategy, and release automation.

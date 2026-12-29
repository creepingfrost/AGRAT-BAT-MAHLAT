# AGRAT – Local Operation and Deployment

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Deployment: Local" src="https://img.shields.io/badge/Deployment-Local-0e8a70?style=flat-square"> <img alt="Platform: Windows" src="https://img.shields.io/badge/Platform-Windows-0078d4?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [Evidence](evidence-management.md) · [🇨🇿 Čeština](../cs/deployment.md)</p>

<p align="center"><b>Architecture decisions:</b> [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md)</p>

---

**Version:** 0.1  
**Status:** DRAFT – operational design  
**Approved model:** fully local Windows desktop application

## 1. Purpose

This document describes AGRAT's operating boundaries on a Windows workstation. It does not replace ADR-002 or pre-empt unresolved installation, encryption, key management, backup, or update decisions.

## 2. Approved operating model

Under ADR-002:
- the GUI, CLI, application services, and analytical modules run locally;
- cases, metadata, and evidence BLOBs are stored in a local SQLite container;
- baseline workflows operate without the internet or a remote server;
- automatic upload of evidence, case data, or analytical outputs to external services is prohibited;
- any network-based import or update must be discussed separately and explicitly authorized.

## 3. Logical deployment

```mermaid
flowchart TB
    USER[Operator] --> GUI[Windows GUI · PySide6]
    USER --> CLI[CLI · Typer + Rich]
    GUI --> CORE[Local application core · Python]
    CLI --> CORE
    CORE --> POLICY[Policy Enforcement]
    CORE --> MODULES[Analytical and acquisition modules]
    CORE --> DB[(SQLite · case database)]
    MODULES --> DB
    DB --> BACKUP[Controlled local backup]
```

The diagram is logical. It does not define a specific directory layout, installer, process topology, or backup format.

## 4. Workstation trust boundary

AGRAT assumes that the workstation is a managed environment under the operator's control. This does not guarantee that the workstation is secure. The operational design must account for:
- access to Windows accounts and local user permissions;
- physical access to the device;
- malware and operating system compromise;
- loss, damage, or theft of the workstation;
- incomplete or unverified backups;
- untrusted imported files and update packages.

AGRAT must not claim that local operation automatically provides secure storage.

## 5. Separation of cases and laboratory research

Investigative cases and vulnerability research activities must be separated through permissions, data contexts, working directories or database containers, and audit records. Laboratory tools must not receive implicit permission to operate against a device registered in an investigative case.

## 6. Updates and imports

Baseline operation must not depend on automatic network updates. Update or CTI packages may be imported in the future through an explicit and audited process, provided their provenance, integrity, compatibility, and rollback method are approved separately.

## 7. Backup and recovery

Backup is essential to the operating model because the case database contains both metadata and binary evidence content. A backup must be consistent, protected, and verifiably restorable. The mere existence of a copy does not prove that recovery will succeed.

Specific frequency, location, retention period, encryption, key management, recovery verification, and disaster procedures remain open decisions.

## 8. Open decisions

Installer and distribution, Windows permissions and user separation, data directories, database encryption, key management, backup and recovery, updates, package signing, diagnostic logs, and secure uninstall.

## 9. Status

DRAFT 0.1. Fully local operation is approved in ADR-002. This document describes logical operating boundaries; specific deployment and recovery procedures have not yet been approved.


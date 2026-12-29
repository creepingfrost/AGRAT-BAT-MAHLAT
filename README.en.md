<div align="center">

# AGRAT – BAT MAHLAT

### Mobile Intelligence · Digital Forensics · Security Research

<p><em>A modular, locally operated platform for acquiring, preserving, analyzing, and correlating digital traces.</em></p>

<img src="docs/assets/h5n1-research-mark.svg" alt="H5N1 Research" width="184">

<p>
<img alt="Project: Architecture phase" src="https://img.shields.io/badge/Project-Architecture_phase-172554?style=flat-square">
<img alt="Documentation: Bilingual CS + EN" src="https://img.shields.io/badge/Documentation-Bilingual_CS_%2B_EN-2563eb?style=flat-square">
<img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square">
<img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square">
<img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
<img alt="Deployment: Local-first" src="https://img.shields.io/badge/Deployment-Local--first-0e8a70?style=flat-square">
<img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square">
<img alt="AI collaboration: ChatGPT" src="https://img.shields.io/badge/AI_collaboration-ChatGPT-10a37f?style=flat-square">
</p>

[Česká dokumentace](README.md) · **English documentation**

</div>

---

> [!IMPORTANT]
> **Current status:** AGRAT is in its documentation and architecture-design phase. The approved technology foundation and ADRs describe the design, not a completed application. Implementation, tests, and security certifications are claimed only when supported by verifiable results.

## About the project

AGRAT is a proposed modular platform for mobile digital forensics, authorized digital data acquisition, security research, threat intelligence, and correlation of digital traces. Its purpose is to produce traceable, reproducible, and technically supported analytical outputs.

<div align="center">

| **ACQUIRE** | **PRESERVE** | **CORRELATE** | **EXPLAIN** |
|:---:|:---:|:---:|:---:|
| Authorized sources and acquisition | Original evidence and provenance | Events, entities, and relationships | Timelines and analytical conclusions |

</div>

> **Core principle:** every finding must be traceable to its source, acquisition method, and analytical procedure. An unknown or inaccessible value is not confirmation of a secure state.

## Architecture at a glance

```mermaid
flowchart LR
    A["Windows GUI<br/>PySide6"] --> C["Application core<br/>Python"]
    B["CLI<br/>Typer + Rich"] --> C
    C --> D["Policy & Authorization"]
    C --> E["Acquisition"]
    C --> F["Intelligence"]
    C --> G["Correlation"]
    C --> H["Evidence Management"]
    E --> I["Android adapter<br/>Kotlin"]
    E --> J["iOS adapter<br/>Swift"]
    D --> K[("SQLite<br/>local case")]
    F --> K
    G --> K
    H --> K
```

<p align="center"><sub>Logical view of the approved direction. This is not an implementation diagram or a claim that the components are already complete.</sub></p>

## Quick navigation

<table>
<tr>
<td width="50%" valign="top">

### 🧭 Start with the design
- [Product scope](docs/en/product-scope.md)
- [System architecture](docs/en/architecture.md)
- [System components](docs/en/system-components.md)
- [Implementation roadmap](docs/en/implementation-roadmap.md)

</td>
<td width="50%" valign="top">

### 🔬 Analytical core
- [Acquisition engine](docs/en/acquisition-engine.md)
- [Intelligence Engine](docs/en/intelligence-engine.md)
- [Correlation Engine](docs/en/correlation-engine.md)
- [Data model](docs/en/data-model.md)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🛡️ Evidence and security
- [Security model](docs/en/security.md)
- [Authorization and module isolation](docs/en/authorization-and-isolation.md)
- [Evidence management](docs/en/evidence-management.md)
- [Evidence integrity and cryptography](docs/en/evidence-integrity.md)

</td>
<td width="50%" valign="top">

### ⚙️ Operations and quality
- [Application services](docs/en/application-services.md)
- [Backup and recovery](docs/en/backup-recovery.md)
- [Platform adapters](docs/en/platform-adapters.md)
- [Testing and validation](docs/en/testing-validation.md)
- [Release engineering](docs/en/release-engineering.md)

</td>
</tr>
</table>

## Approved technology foundation

| Layer | Technology |
|---|---|
| Application and analytical core | **Python 3.13+** |
| Windows GUI | PySide6 / Qt |
| CLI | Typer + Rich |
| Local database and evidence BLOBs | SQLite |
| Data validation | Pydantic |
| Cryptographic operations | Cryptography |
| Android adapter | Kotlin |
| iOS adapter | Swift |

See [ADR-003](docs/en/decisions/ADR-003-technology-foundation.md) for technology responsibilities and boundaries.

## Project principles

- **Local operation:** normal workflows do not require a cloud service or remote server.
- **Authorized acquisition:** data is acquired only through lawful and documented methods.
- **Zero-root forensics:** normal analysis does not require root, jailbreak, or bootloader unlocking.
- **Evidence integrity:** original evidence is separated from working copies and analytical interpretations.
- **Provenance:** analytical relationships and conclusions must have traceable origins.
- **Security boundaries:** active vulnerability research is isolated from acquisition and permitted only in an authorized laboratory.
- **Explicit uncertainty:** inaccessible data and the absence of an indicator do not prove that compromise did not occur.

## Documentation

The Czech and English documentation are equivalent in scope and technical detail. The complete chapter catalogue follows below.


| Area | Czech | English |
|---|---|---|
| Product scope | [Rozsah produktu](docs/cs/product-scope.md) | [Product scope](docs/en/product-scope.md) |
| Architecture | [Architektura](docs/cs/architecture.md) | [Architecture](docs/en/architecture.md) |
| Security model | [Bezpečnost](docs/cs/security.md) | [Security](docs/en/security.md) |
| Data model | [Datový model](docs/cs/data-model.md) | [Data model](docs/en/data-model.md) |
| Testing and validation | [Testování](docs/cs/testing-validation.md) | [Testing & validation](docs/en/testing-validation.md) |
| Local operation and deployment | [Nasazení](docs/cs/deployment.md) | [Deployment](docs/en/deployment.md) |
| Intelligence engine | [Intelligence Engine](docs/cs/intelligence-engine.md) | [Intelligence Engine](docs/en/intelligence-engine.md) |
| Correlation engine | [Korelační engine](docs/cs/correlation-engine.md) | [Correlation Engine](docs/en/correlation-engine.md) |
| Acquisition engine | [Akvizice](docs/cs/acquisition-engine.md) | [Acquisition engine](docs/en/acquisition-engine.md) |
| Evidence management | [Správa důkazů](docs/cs/evidence-management.md) | [Evidence management](docs/en/evidence-management.md) |
| System components | [Systémové komponenty](docs/cs/system-components.md) | [System components](docs/en/system-components.md) |
| Application services and internal contracts | [Aplikační služby](docs/cs/application-services.md) | [Application services](docs/en/application-services.md) |
| Authorization and module isolation | [Autorizace a izolace](docs/cs/authorization-and-isolation.md) | [Authorization & isolation](docs/en/authorization-and-isolation.md) |
| Evidence integrity and cryptography | [Integrita důkazů](docs/cs/evidence-integrity.md) | [Evidence integrity](docs/en/evidence-integrity.md) |
| Backup and recovery | [Zálohování](docs/cs/backup-recovery.md) | [Backup & recovery](docs/en/backup-recovery.md) |
| Mobile adapters | [Platformní adaptéry](docs/cs/platform-adapters.md) | [Platform adapters](docs/en/platform-adapters.md) |
| Build and distribution | [Release engineering](docs/cs/release-engineering.md) | [Release engineering](docs/en/release-engineering.md) |
| Implementation plan | [Roadmapa](docs/cs/implementation-roadmap.md) | [Implementation roadmap](docs/en/implementation-roadmap.md) |
| Architecture decisions | [ADR index](docs/cs/decisions/) | [ADR index](docs/en/decisions/) |
| Open technical decisions | [Registr rozhodnutí](docs/cs/decision-backlog.md) | [Open decision register](docs/en/decision-backlog.md) |

### Architecture decisions

| ADR | Topic | Status |
|---|---|---|
| [ADR-001](docs/en/decisions/ADR-001-platform-strategy.md) | Target platforms | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-002](docs/en/decisions/ADR-002-deployment-model.md) | Fully local operation | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-003](docs/en/decisions/ADR-003-technology-foundation.md) | Technology foundation | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-004](docs/en/decisions/ADR-004-evidence-storage.md) | Evidence storage in SQLite BLOBs | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-005](docs/en/decisions/ADR-005-data-model.md) | Data model and relationship graph | <img alt="Status: Proposed" src="https://img.shields.io/badge/Status-Proposed-8957e5?style=flat-square"> |

## Approved technology foundation

| Layer | Technology |
|---|---|
| Application and analytical core | Python 3.13+ |
| Windows GUI | PySide6 / Qt |
| CLI | Typer + Rich |
| Local database and evidence BLOBs | SQLite |
| Data validation | Pydantic |
| Cryptographic operations | Cryptography |
| Android adapter | Kotlin |
| iOS adapter | Swift |

See [ADR-003](docs/en/decisions/ADR-003-technology-foundation.md) for technology responsibilities and boundaries.

## Project principles

- **Local operation:** normal workflows do not require a cloud service or remote server.
- **Authorized acquisition:** data is acquired only through lawful and documented methods.
- **Zero-root forensics:** normal analysis does not require root, jailbreak, or bootloader unlocking.
- **Evidence integrity:** original evidence is separated from working copies and analytical interpretations.
- **Provenance:** analytical relationships and conclusions must have traceable origins.
- **Security boundaries:** active vulnerability research is isolated from acquisition and permitted only in an authorized laboratory.
- **Explicit uncertainty:** inaccessible data and the absence of an indicator do not prove that compromise did not occur.

## Documentation rules

- Czech and English versions must be equivalent in scope and technical detail.
- Technical decisions are discussed first and recorded in ADRs.
- A `PROPOSED` status is not approval; implementation specifications require the relevant decision.
- Changes to one language version require review of its counterpart.
- Badges and status indicators must reflect the actual repository state; unsupported claims are not allowed.

## Current phase

**Documentation and architecture.** Implementation is outside the scope of this phase. ADR-005 remains open, with its remaining topics subject to staged review and approval.

---

<div align="center">

**AGRAT – BAT MAHLAT** · H5N1 Research Identity

</div>

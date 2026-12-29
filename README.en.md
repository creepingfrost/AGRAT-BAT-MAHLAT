<div align="center">

# AGRAT – BAT MAHLAT

### Mobile Intelligence · Digital Forensics · Security Research

<p><em>A modular, locally operated platform for acquiring, preserving, analyzing, and correlating digital traces.</em></p>

<img src="https://raw.githubusercontent.com/creepingfrost/AGRAT-BAT-MAHLAT/docs/foundation-draft/docs/assets/h5n1-research-mark.svg" alt="H5N1 Research" width="184">

<p>
<img alt="Project: Foundation build" src="https://img.shields.io/badge/Project-Foundation_build-172554?style=flat-square">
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
> **Current status:** AGRAT is in the FOUNDATION phase. The project is incrementally building a locally operated platform for mobile intelligence, digital forensics, and security research. The current distribution includes an installable Python package and a basic command-line interface.

## Run from GitHub (Windows PowerShell)

### Requirements

- Windows 10/11
- Git
- Python 3.13 or newer
- Python Launcher for Windows (`py`)

### Install and run

Run the following commands in PowerShell:

```powershell
git clone https://github.com/creepingfrost/AGRAT-BAT-MAHLAT.git
Set-Location AGRAT-BAT-MAHLAT

py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -e ".[dev]"

agrat --help
agrat status
agrat version
```

If PowerShell blocks virtual-environment activation, allow it only for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Run without activating the virtual environment

After installation, the CLI can be invoked directly:

```powershell
.\.venv\Scripts\agrat.exe status
.\.venv\Scripts\python.exe -m agrat status
```

### Development installation and tests

The optional `dev` dependency group also installs Ruff, mypy, and pytest. Run the tests with:

```powershell
pytest
```

For a regular installation without development tools, use this command instead:

```powershell
python -m pip install -e .
```

### Available commands

- `agrat --help` – list available commands.
- `agrat status` – show implementation status and available capabilities.
- `agrat version` – show the package version.

The platform is being developed in successive stages. The current commands let you verify the installation, version, and status of the application foundation.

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
- [Product scope](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/product-scope.md)
- [System architecture](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/architecture.md)
- [System components](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/system-components.md)
- [Implementation roadmap](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/implementation-roadmap.md)

</td>
<td width="50%" valign="top">

### 🔬 Analytical core
- [Acquisition engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/acquisition-engine.md)
- [Intelligence Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/intelligence-engine.md)
- [Correlation Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/correlation-engine.md)
- [Data model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/data-model.md)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🛡️ Evidence and security
- [Security model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/security.md)
- [Authorization and module isolation](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/authorization-and-isolation.md)
- [Evidence management](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/evidence-management.md)
- [Evidence integrity and cryptography](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/evidence-integrity.md)

</td>
<td width="50%" valign="top">

### ⚙️ Operations and quality
- [Application services](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/application-services.md)
- [Backup and recovery](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/backup-recovery.md)
- [Platform adapters](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/platform-adapters.md)
- [Testing and validation](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/testing-validation.md)
- [Release engineering](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/release-engineering.md)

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

See [ADR-003](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/ADR-003-technology-foundation.md) for technology responsibilities and boundaries.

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
| Product scope | [Rozsah produktu](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/product-scope.md) | [Product scope](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/product-scope.md) |
| Architecture | [Architektura](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/architecture.md) | [Architecture](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/architecture.md) |
| Security model | [Bezpečnost](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/security.md) | [Security](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/security.md) |
| Data model | [Datový model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/data-model.md) | [Data model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/data-model.md) |
| Testing and validation | [Testování](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/testing-validation.md) | [Testing & validation](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/testing-validation.md) |
| Local operation and deployment | [Nasazení](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/deployment.md) | [Deployment](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/deployment.md) |
| Intelligence engine | [Intelligence Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/intelligence-engine.md) | [Intelligence Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/intelligence-engine.md) |
| Correlation engine | [Korelační engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/correlation-engine.md) | [Correlation Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/correlation-engine.md) |
| Acquisition engine | [Akvizice](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/acquisition-engine.md) | [Acquisition engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/acquisition-engine.md) |
| Evidence management | [Správa důkazů](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/evidence-management.md) | [Evidence management](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/evidence-management.md) |
| System components | [Systémové komponenty](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/system-components.md) | [System components](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/system-components.md) |
| Application services and internal contracts | [Aplikační služby](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/application-services.md) | [Application services](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/application-services.md) |
| Authorization and module isolation | [Autorizace a izolace](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/authorization-and-isolation.md) | [Authorization & isolation](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/authorization-and-isolation.md) |
| Evidence integrity and cryptography | [Integrita důkazů](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/evidence-integrity.md) | [Evidence integrity](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/evidence-integrity.md) |
| Backup and recovery | [Zálohování](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/backup-recovery.md) | [Backup & recovery](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/backup-recovery.md) |
| Mobile adapters | [Platformní adaptéry](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/platform-adapters.md) | [Platform adapters](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/platform-adapters.md) |
| Build and distribution | [Release engineering](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/release-engineering.md) | [Release engineering](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/release-engineering.md) |
| Implementation plan | [Roadmapa](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/implementation-roadmap.md) | [Implementation roadmap](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/implementation-roadmap.md) |
| Architecture decisions | [ADR index](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/) | [ADR index](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/) |
| Open technical decisions | [Registr rozhodnutí](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decision-backlog.md) | [Open decision register](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decision-backlog.md) |

### Architecture decisions

| ADR | Topic | Status |
|---|---|---|
| [ADR-001](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/ADR-001-platform-strategy.md) | Target platforms | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-002](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/ADR-002-deployment-model.md) | Fully local operation | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-003](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/ADR-003-technology-foundation.md) | Technology foundation | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-004](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/ADR-004-evidence-storage.md) | Evidence storage in SQLite BLOBs | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-005](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/ADR-005-data-model.md) | Data model and relationship graph | <img alt="Status: Proposed" src="https://img.shields.io/badge/Status-Proposed-8957e5?style=flat-square"> |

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

See [ADR-003](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/ADR-003-technology-foundation.md) for technology responsibilities and boundaries.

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

**Foundation.** The initial Python package and CLI are implemented. The broader capabilities described in the product vision and ADRs will be delivered incrementally. ADR-005 remains open, with its remaining topics subject to staged review and approval.

---

<div align="center">

**AGRAT – BAT MAHLAT** · H5N1 Research Identity

</div>

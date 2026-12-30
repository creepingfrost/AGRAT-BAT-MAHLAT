<div align="center">

# AGRAT – BAT MAHLAT

### Mobile Intelligence · Digital Forensics · Security Research

<p><em>A modular, locally operated platform for acquiring, preserving, analyzing, and correlating digital traces.</em></p>

<img src="assets/branding/agrat-icon.svg" alt="AGRAT" width="144">

<p>
<img alt="Project: Foundation build" src="https://img.shields.io/badge/Project-Foundation_build-172554?style=flat-square">
<img alt="Documentation: Bilingual CS + EN" src="https://img.shields.io/badge/Documentation-Bilingual_CS_%2B_EN-2563eb?style=flat-square">
<img alt="Deployment: Local-first" src="https://img.shields.io/badge/Deployment-Local--first-0e8a70?style=flat-square">
</p>

[Česká dokumentace](README.md) · **English documentation**

</div>

---

> [!IMPORTANT]
> **Current status:** AGRAT 0.2.0-beta.1 is a test beta. Local SQLite case metadata management, the desktop workspace, and CLI are functional. Device acquisition, binary evidence storage, and analysis modules are not implemented. Use synthetic test data only; the database is not encrypted and this beta must not be used for real investigative material.

## About the project

AGRAT is a modular platform for mobile digital forensics, authorized digital data acquisition, security research, threat intelligence, and correlation of digital traces. Its purpose is to produce traceable, reproducible, and technically supported analytical outputs.

<div align="center">

| **ACQUIRE** | **PRESERVE** | **CORRELATE** | **EXPLAIN** |
|:---:|:---:|:---:|:---:|
| Authorized sources and acquisition | Original evidence and provenance | Events, entities, and relationships | Timelines and analytical conclusions |

</div>

> **Core principle:** every finding must be traceable to its source, acquisition method, and analytical procedure. An unknown or inaccessible value is not confirmation of a secure state.

## Architecture

```mermaid
flowchart LR
    A["Windows GUI"] --> C["Application core"]
    B["CLI"] --> C
    C --> D["Policy & Authorization"]
    C --> E["Acquisition"]
    C --> F["Intelligence"]
    C --> G["Correlation"]
    C --> H["Evidence Management"]
    E --> I["Android adapter"]
    E --> J["iOS adapter"]
    D --> K[("SQLite · local data")]
    F --> K
    G --> K
    H --> K
```

<p align="center"><sub>Logical view of the approved direction, not a claim that every component is already implemented.</sub></p>

## Project principles

- **Local operation:** normal workflows do not require a cloud service or remote server.
- **Authorized acquisition:** data is acquired only through lawful and documented methods.
- **Zero-root forensics:** normal analysis does not require root, jailbreak, or bootloader unlocking.
- **Evidence integrity:** original evidence is separated from working copies and analytical interpretations.
- **Provenance:** analytical relationships and conclusions must have traceable origins.
- **Security boundaries:** active vulnerability research is isolated from acquisition and permitted only in an authorized laboratory.
- **Explicit uncertainty:** inaccessible data and the absence of an indicator do not prove that compromise did not occur.

## Documentation

The Czech and English documentation are equivalent in scope and technical detail. The design documentation describes the target architecture, security model, and approved technical decisions.

- [Product scope](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/product-scope.md)
- [System architecture](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/architecture.md)
- [Security model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/security.md)
- [Data model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/data-model.md)
- [Architecture decisions](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/)

---

<div align="center">

**AGRAT – BAT MAHLAT** · Civilian Mobile Intelligence & Digital Forensics

</div>

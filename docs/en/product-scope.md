# AGRAT – Product Scope

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Project home](../../README.en.md) · [Product scope](product-scope.md) · [System components](system-components.md) · [🇨🇿 Česká verze](../cs/product-scope.md)

**Architecture decisions:** [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Version:** 0.2  
**Status:** DRAFT – pending discussion and approval  
**Language:** English  
**Requirement:** R-007 – complete Czech and English documentation

## 1. Purpose

AGRAT is a proposed modular platform for mobile digital forensics, authorized digital data acquisition, security research, threat intelligence, and correlation of digital traces.

The platform is intended to consolidate data from mobile devices and other lawfully accessible sources. Its purpose is to produce traceable, reproducible, and technically supported analytical outputs.

## 2. Product Objectives

- Identify the technical capabilities and security state of supported mobile devices.
- Acquire data only through authorized and documented methods.
- Analyze system, application, and other digital artifacts.
- Assess known vulnerabilities and security indicators.
- Detect signs of compromise and known spyware families.
- Correlate events and metadata from multiple independent sources.
- Reconstruct temporal and spatial relationships while preserving uncertainty.
- Preserve evidence integrity and chain of custody.
- Produce understandable, reproducible, and reviewable reports.

## 3. Target Platforms

### 3.1 Desktop Environment

Windows is the primary desktop platform. AGRAT will be delivered as a desktop application with a graphical user interface (GUI) and a command-line interface (CLI).

The GUI and CLI will use a shared application and analytical core. The approved technology foundation is Python 3.13+; the Windows GUI uses PySide6 / Qt and the CLI uses Typer + Rich. The remaining approved technologies and mobile adapter boundaries are defined in ADR-003. Application packaging, signing, and distribution remain open technical decisions.

### 3.2 Analyzed Mobile Platforms

The target mobile platforms are Android and iOS. Support will be implemented through platform-specific adapters in Kotlin for Android and Swift for iOS, only where required native APIs or permissions are not available from Python.

Supporting both platforms does not imply identical acquisition capabilities. Data availability depends on OS version, manufacturer, device configuration, permissions, available interfaces, and the legal authority for data acquisition.

## 4. Functional Scope

Proposed functional areas:

1. Device Intelligence – device technical profile and available capabilities.
2. Mobile Acquisition – authorized acquisition of available data.
3. Bluetooth Intelligence – analysis of lawfully acquired Bluetooth events and metadata.
4. Location Intelligence – analysis of available location artifacts and records.
5. Telecom Metadata Analysis – analysis of lawfully obtained operational metadata without intercepting communication content.
6. Artifact Analysis – analysis of files, databases, logs, and application artifacts.
7. Vulnerability Intelligence – correlation of CVEs, security bulletins, and technical information.
8. Spyware Detection – detection of known indicators and suspicious artifacts.
9. Intelligence Correlation – correlation of findings from multiple sources.
10. Timeline Reconstruction – temporal reconstruction of events.
11. Evidence Management – evidence, integrity, and chain-of-custody management.
12. Forensic Reporting – generation of reviewable reports.
13. Policy Enforcement – enforcement of security and authorization rules.
14. Research Laboratory – isolated environment for authorized vulnerability research.

This list defines a proposed scope, not an approved implementation priority.

## 5. Security and Legal Boundaries

AGRAT must not be used for unauthorized surveillance, covert collection of private data, security bypass, or intrusion into third-party devices.

Acquisition must have a documented legal basis or other applicable authorization and must remain within its scope. In-app user consent alone does not replace legal authority.

Active vulnerability research and exploit PoCs are separated from investigative operations and may only take place in an authorized, controlled laboratory environment.

## 6. Evidence Integrity Principles

- Original acquired data must be separated from working copies.
- The acquisition method, time, source, and context must be recorded.
- Integrity must be verifiable using cryptographic hashes.
- Analytical conclusions must reference specific input artifacts.
- The system must distinguish confirmed findings, suspicions, unconfirmed indicators, and insufficient data.
- Unavailable data must not be interpreted as evidence of a secure state.
- No output may claim the absolute absence of compromise.

## 7. Product Output

The output of an investigation will be a structured case containing source data, acquisition records, integrity verification, analytical findings, correlations, a timeline, analysis limitations, and a final report.

Every conclusion must be traceable to specific evidence, the method used, and known limitations.

## 8. Out of Scope

The following activities are outside the permitted scope of AGRAT:

- unauthorized acquisition of data from third-party devices;
- covert surveillance or stealth installation of monitoring software;
- bypassing locks, accounts, or security controls to obtain unauthorized access;
- remotely executing exploits against devices under investigation;
- presenting correlation as automatic proof of identity or guilt.

## 9. Open Questions

- Exact supported Android and iOS versions.
- Scope of supported and authorized acquisition methods for each platform.
- Module priorities and implementation sequence.
- Data schema, migrations, indexing, and BLOB handling limits under ADR-004 and ADR-005.
- Encryption, key management, backup, and recovery.
- Application packaging, signing, updates, and distribution.

Every major technical decision will be discussed and recorded in an ADR.

## 10. Document Status

DRAFT 0.2. This document is pending joint technical review and approval. Changes to the English version must be synchronized with the corresponding Czech version.

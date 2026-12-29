# ADR-002 – Deployment Model: Fully Local

<p align="center"><img src="../../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Decision: Approved" src="https://img.shields.io/badge/Decision-Approved-2ea44f?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Project home](../../../README.en.md) · [Product scope](../product-scope.md) · [System components](../system-components.md) · [🇨🇿 Česká verze](../../cs/decisions/ADR-002-deployment-model.md)

**Architecture decisions:** [ADR-001](ADR-001-platform-strategy.md) · [ADR-002](ADR-002-deployment-model.md) · [ADR-003](ADR-003-technology-foundation.md) · [ADR-004](ADR-004-evidence-storage.md) · [ADR-005](ADR-005-data-model.md)</p>

---

**Status:** APPROVED  
**Decision date:** 2026-12-29  
**Scope:** operational model, data processing, and placement of analytical components

## Context

AGRAT will process sensitive mobile and forensic data. The project must therefore determine whether normal operation depends on remote infrastructure, servers, or cloud services.

## Considered Options

- **A – Fully local:** the application, analytical components, cases, and evidence data are operated and stored on the workstation.
- **B – Hybrid:** a local application and local data with optional remote services.
- **C – Server-based:** a central server performs the primary processing and storage, while the desktop acts as a client.

## Decision

Option **A – Fully local operation** was selected.

AGRAT will be designed as a standalone Windows desktop application. Normal case creation, acquisition, analysis, correlation, evidence management, and report generation must not require a remote server or cloud service.

### Binding Architectural Consequences

- Application and analytical components run locally on the workstation.
- Cases and evidence data are stored in local storage under the operator's control.
- The core workflow must be available without an internet connection.
- Automatic transmission of evidence, telemetry containing case data, or analytical outputs to external services is not permitted.
- The GUI and CLI use the local application core.
- The security model must account for physical access to the workstation, operating-system permissions, storage encryption, and backups.

## What This Decision Does Not Determine

This ADR does not specify:
- the database or local storage format;
- data directory locations;
- encryption algorithms or key management;
- backup and recovery procedures;
- whether manually imported update packages or threat-intelligence data obtained outside AGRAT will be supported;
- whether any future feature may optionally communicate with external sources.

Any optional network-enabled feature must be discussed separately, explicitly authorized, and must not be a prerequisite for core operation. Automatic transmission of evidence data remains prohibited.

## Consequences

**Benefits**
- control over the location of sensitive data;
- no dependency on remote service availability;
- support for isolated or offline operation;
- reduced external attack surface and clearer data-flow boundaries.

**Trade-offs and limitations**
- compute and storage requirements are carried by the workstation;
- updates and data sharing between analysts require a separately designed process;
- workstation loss or failure can threaten data availability unless backups are properly designed;
- multi-user scaling is not part of this deployment model.

## Approval Status

The user approved fully local operation. Specific storage, encryption, backup, and optional network communication policies remain open decisions.

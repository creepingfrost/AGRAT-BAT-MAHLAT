# ADR-002 – Deployment Model: Fully Local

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

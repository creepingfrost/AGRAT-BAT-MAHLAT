# AGRAT – System Components

**Version:** 0.1  
**Status:** DRAFT – logical design, not an implementation specification  
**Based on:** Product Scope 0.1, ADR-001

## 1. Purpose

This document describes AGRAT's logical components, responsibilities, boundaries, and relationships. Specific technologies, frameworks, databases, and protocols remain open decisions.

## 2. Target Environments

### 2.1 Windows Desktop Application

AGRAT will be a Windows desktop application with two interfaces:

- **GUI:** case management, workflow configuration, findings visualization, timelines, evidence management, and reports.
- **CLI:** automation, batch operations, scripting, exports, and reproducible tasks.

Both interfaces must use the same application services and analytical core. Neither the GUI nor the CLI may contain a separate copy of analytical logic.

### 2.2 Mobile Adapters

Android and iOS will be served by separate platform adapters. An adapter may expose only capabilities that are available and authorized on the specific device and OS version.

The system must not assume identical capabilities across all devices.

## 3. Logical Components

### 3.1 Presentation Layer

Provides the GUI and CLI entry points. It displays task status, cases, and analytical outputs. It does not perform direct acquisition or independent analysis.

### 3.2 Application Core

Coordinates cases, tasks, and communication between modules. It provides input and output validation, configuration management, task lifecycle management, and consistent error states.

### 3.3 Policy Enforcement Core

Enforces permissions, permitted operation scope, approved acquisition methods, and separation between investigative operations and laboratory research. Security rules must be enforced in the core, not only in the GUI.

### 3.4 Device Intelligence Engine

Builds a technical device profile from available information, such as manufacturer, model, OS, security update version, security properties, available interfaces, and acquisition capabilities.

Each data point must include its source, acquisition method, observation time, and availability state.

### 3.5 Mobile Acquisition Engine

Coordinates authorized data acquisition through Android and iOS adapters. It must record the method, permissions, time, outcome, limitations, and errors.

Acquisition outcomes must distinguish at least complete, partial, failed, and unavailable acquisition. Unavailability must not be interpreted as the absence of artifacts.

Standard workflows do not assume rooting, jailbreaking, bootloader unlocking, or modification of protected system components.

### 3.6 Intelligence Engines

Specialized modules for:
- Bluetooth Intelligence;
- Location Intelligence;
- Telecom Metadata Analysis;
- Artifact Analysis;
- Vulnerability Intelligence;
- Spyware Detection.

Each module must define data inputs, outputs, supported formats, required capabilities, limitations, analytical rule version, and result reproducibility method.

### 3.7 Intelligence Correlation Engine

Links findings from multiple sources. Every correlation must preserve references to input artifacts, the linking rule or method, confidence level, and relevant alternative explanations.

Correlation alone is not proof of a person's identity, device ownership, or physical presence at a location.

### 3.8 Timeline Engine

Normalizes events into a common timeline. It preserves the original timestamp, original time zone, normalized value, precision, source, and any temporal uncertainty.

### 3.9 Evidence Management

Manages original data, working copies, cryptographic hashes, manifests, access history, and chain of custody. Analytical modules operate on controlled working copies, not on an uncontrolled mutable original.

### 3.10 Reporting Engine

Produces reports that separate facts, analytical interpretations, and conclusions. Reports identify sources, methods, timestamps, confidence, limitations, and unavailable data.

### 3.11 Research Laboratory

A separate environment for authorized vulnerability research. It must have its own authorization, target-scope restrictions, execution isolation, and audit trail. It must not provide a path for running exploits against devices under investigation.

## 4. Logical Workflow

1. The user creates a case.
2. The Application Core and Policy Enforcement validate authorization and scope.
3. Device Intelligence identifies available technical information.
4. The Acquisition Engine evaluates supported and authorized methods.
5. Acquired data is transferred to Evidence Management and its integrity is verified.
6. Analytical modules process working copies.
7. The Correlation Engine links relevant findings.
8. The Timeline Engine creates a temporal reconstruction.
9. The Reporting Engine prepares the output.
10. Audit and evidence records remain part of the case.

## 5. Fundamental Boundaries

- The GUI and CLI access functionality through a shared application interface.
- Acquisition and analytical operations are subject to Policy Enforcement.
- Original evidence is separated from working copies.
- Every module output must be traceable and versioned.
- An unknown or unavailable state must not automatically be treated as secure.
- Laboratory research is separated from investigative cases.

## 6. Open Technical Decisions

- Specific local storage, database, and data management design.
- Programming language and technology stack.
- Database, indexing, and evidence storage.
- Communication interfaces and internal API model.
- Analytical module isolation and execution.
- Backup, encryption, and key management.
- Application distribution, updates, and signing.
- Specific Android and iOS acquisition adapters.

Each decision will be discussed separately and recorded in an ADR.

## 7. Status

DRAFT 0.1. This document describes a logical design and does not authorize specific implementation choices.

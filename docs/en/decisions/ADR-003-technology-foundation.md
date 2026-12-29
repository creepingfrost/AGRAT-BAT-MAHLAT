# ADR-003 – Programming Language and Technology Foundation

**Status:** APPROVED  
**Decision date:** 2026-12-29  
**Scope:** primary language, desktop interface, CLI, local database, data validation, cryptographic operations, and mobile adapters

## Context

AGRAT requires a consistent technology foundation for a fully local Windows application with a graphical interface and CLI, a shared application and analytical core, and separate adapters for Android and iOS.

The technology choices must support forensic processing, reproducibility, offline operation, dependency control, and long-term maintainability. A programming language or framework is not a security guarantee by itself; security must be provided through architecture, permission enforcement, isolation, dependency management, testing, and auditability.

## Considered Directions

Python, C#/.NET, TypeScript with an alternative runtime, and other compiled languages were discussed during the design process. Python was selected as the primary language for this project. C, C#, .NET, TypeScript, Mojo, and Nim are not part of the approved primary technology foundation.

## Decision

The approved AGRAT technology stack is:

| Area | Technology | Responsibility |
|---|---|---|
| Primary language | **Python 3.13+** | Application and analytical core, acquisition, forensic modules, correlation, and threat intelligence |
| Windows GUI | **PySide6 / Qt** | Desktop graphical interface |
| CLI | **Typer + Rich** | Command-line interface, automation, and structured terminal output |
| Local database | **SQLite** | Cases, metadata, events, and correlation relationships |
| Data validation | **Pydantic** | Validation of data structures, configurations, and exchange formats |
| Cryptographic operations | **Cryptography** | Cryptographic primitives and operations required for integrity and data protection |
| Android adapter | **Kotlin** | Native integration only where required Android APIs or permissions are not available from Python |
| iOS adapter | **Swift** | Native integration only where required iOS APIs or permissions are not available from Python |

Python will be the primary language of the application and analytical core. The GUI and CLI will use the same application services and must not contain duplicate implementations of analytical logic.

Kotlin and Swift are permitted only as purpose-specific platform adapters for mobile operating systems. They do not change the project's primary language or move the analytical core into those languages.

## Binding Boundaries

- **C, C#, .NET, TypeScript, Mojo, and Nim are not part of the approved technology foundation.**
- Python remains the primary language for the desktop application, application core, and analytical modules.
- PySide6 / Qt provides the Windows GUI; Typer + Rich provide the CLI.
- The GUI and CLI use shared application services and the same security controls.
- SQLite is the approved local database. Its specific schema, migrations, indexing, and data-retention rules will be addressed separately.
- Kotlin and Swift are used only for necessary native mobile integration. Their use must be justified by a specific platform limitation.
- No language or library may bypass the Policy Enforcement Core.
- Dependencies must be versioned, reviewed, and obtained from trusted sources. Their origin and versions must be traceable.
- The cryptographic library does not, by itself, define the security protocol, algorithm policy, or key management; these require separate decisions.
- The minimum Python version is set to 3.13. The exact supported minor version, runtime pinning method, and update policy will be defined as part of the build and release process.

## Consequences

**Benefits**
- one primary language for application and analytical logic;
- shared application services between the GUI and CLI;
- a local database without mandatory server infrastructure;
- separation of platform-specific mobile functionality from the shared core;
- use of an established ecosystem for analytics, data validation, and forensic processing.

**Limitations and Risks**
- the Python runtime and its dependencies increase the distributed package footprint and require disciplined supply-chain management;
- mobile functionality is constrained by the Android and iOS security models;
- native Kotlin and Swift adapters introduce separate build and testing requirements;
- PySide6 / Qt requires verification of licensing terms, distribution method, and target-system compatibility;
- technology selection alone does not guarantee security, integrity, or forensic correctness.

## What This ADR Does Not Determine

This decision does not specify:
- the exact repository structure and module packaging;
- internal APIs and communication protocols between the core and mobile adapters;
- database schema, migrations, and retention rules;
- specific encryption profiles, key management, or full-storage encryption;
- backup and recovery strategy;
- exact application packaging, signing, and update mechanisms;
- the exact list and versions of third-party dependencies.

These areas will be discussed in separate ADRs or implementation specifications.

## Approval Status

The technology foundation specified in this ADR is **approved**. It is the binding baseline for subsequent AGRAT design and implementation. Changing the primary language or any of the listed core technologies requires a new, explicitly approved decision.

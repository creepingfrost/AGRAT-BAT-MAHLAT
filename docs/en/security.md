# AGRAT – Security Model
<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile: Android + iOS" src="https://img.shields.io/badge/Mobile-Android_%2B_iOS-3a7d44?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Product scope](product-scope.md) · [Components](system-components.md) · [🇨🇿 Čeština](../cs/security.md)</p>

<p align="center"><b>Architecture decisions:</b> [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Version:** 0.1  
**Status:** DRAFT – security design  
**Normative requirements:** R-001 through R-006  
**Related decisions:** ADR-001, ADR-002, ADR-003, ADR-004, ADR-005

## 1. Security objectives

The security model must protect evidence, prevent unauthorized acquisition, separate normal investigative operations from laboratory research, and make every sensitive action auditable. Security must not depend solely on the UI, operator goodwill, or a module's name.

## 2. Baseline requirements

| ID | Requirement | Architectural enforcement |
|---|---|---|
| R-001 | Zero-Root Forensics | normal acquisition without root, jailbreak, bootloader unlocking, or modification of protected components |
| R-002 | Least Privilege Acquisition | minimum permissions; record method and access limitations |
| R-003 | Capability Detection | discover capabilities for the specific model, OS, version, and configuration |
| R-004 | Automated Device Security Assessment | PASS / FAIL / UNKNOWN / NOT ACCESSIBLE; unavailable is not PASS |
| R-005 | Vulnerability Intelligence & Defensive Research | detection, correlation, and safe laboratory validation |
| R-006 | Controlled Vulnerability Research & Authorized Testing | active testing only in an authorized isolated lab with enforced scope and audit |

## 3. Trust boundaries

```mermaid
flowchart TB
    USER[Operator] --> UI[GUI / CLI · untrusted input]
    UI --> APP[Application Core]
    APP --> AUTH[Authorization & Scope Gate]
    AUTH -->|allowed| ACQ[Acquisition boundary]
    AUTH -->|denied| DENY[Denial + audit]
    ACQ --> DEVICE[Device / import source]
    ACQ --> INGEST[Evidence ingestion]
    INGEST --> STORE[(SQLite case container)]
    STORE --> WORK[Separate working copy]
    WORK --> ANALYSIS[Analytical modules]
    LAB[Isolated research laboratory] --> LABGATE[Separate authorization + scope]
    LABGATE --> LABRUN[Laboratory run]
    LABRUN --> AUDIT[Audit evidence]
    ANALYSIS --> AUDIT
    DENY --> AUDIT
```

User input, imported files, mobile devices, and analytical modules are separate trust boundaries. Data from these sources is treated as untrusted until validated.

## 4. Authorization enforcement

Every sensitive operation must pass a central pre-execution control that verifies:

1. operator identity and permissions within the local application;
2. the active case and its documented scope;
3. the legal basis or other documented authority for the source;
4. the permitted acquisition method and required permissions;
5. capabilities and limitations of the specific device;
6. whether the operation belongs to normal forensic mode or the separate research laboratory.

The decision must be explicit. An unknown or unverifiable state denies the protected operation. The UI must not be the only enforcement point.

## 5. Separation of investigation and research

The normal investigative environment must not execute exploit PoCs or active testing against a device under investigation. The laboratory must have separate authorization, an explicit allowlist of targets, time- or purpose-bound scope, execution isolation, and an audit of inputs, outputs, and artifacts.

Laboratory outputs may enter threat intelligence only through a controlled data import. This must not transfer the ability to execute laboratory operations into a normal case.

## 6. Evidence protection

- an original BLOB must not be modified through normal analytical workflows after ingestion;
- each working copy must link to its original, creation reason, and transformation history;
- every ingest and export must create an audit event;
- failed or interrupted ingestion must be marked incomplete and must not be presented as complete evidence;
- cryptographic integrity must be verifiable; the specific algorithm and key management remain open decisions;
- automatic evidence uploads outside the local workstation are prohibited.

## 7. Device state and interpretation

Automated assessment uses these states:

| State | Meaning |
|---|---|
| PASS | the check ran and met its defined criterion |
| FAIL | the check ran and did not meet its criterion |
| UNKNOWN | the result cannot be reliably determined |
| NOT ACCESSIBLE | the required value or interface is unavailable |

PASS applies only to the specific check and its conditions. It does not confirm that a device is completely secure. Unavailable data must not be interpreted as a secure state.

## 8. Audit and accountability

Audit records should capture at least the actor, time, case, operation, target source, method, authorization result, state changes, and references to created evidence records. Audit records must not unnecessarily duplicate sensitive evidence content.

## 9. Threats and mitigations

| Threat | Required mitigation |
|---|---|
| Unauthorized acquisition | central Authorization & Scope Gate; fail-closed behavior |
| Evidence tampering | immutable original, working copies, integrity verification, audit |
| Malformed or malicious artifact | validation, safe parsing, resource limits, parser isolation |
| Correlation mistaken for fact | separate findings and hypotheses, provenance, explicit uncertainty |
| Laboratory module misuse | separate environment, target allowlist, isolation, and audit |
| Data leakage | local operation, no automatic uploads, controlled storage access |

## 10. Open security decisions

The local user/role model, database and backup encryption, key management, hash algorithm, sandbox technology, package signing, and workstation-compromise response require separate technical decisions.

## 11. Document status

DRAFT 0.1. This document translates approved security requirements into logical controls. It does not replace a detailed threat model or security testing of the implementation.

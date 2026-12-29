# AGRAT – Authorization and Module Isolation

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [🇨🇿 Čeština](../cs/authorization-and-isolation.md)</p>

---

**Version:** 0.1 · **Status:** DRAFT – security specification · **Requirements:** R-002, R-003, R-005, R-006

## 1. Security invariant

No module may decide on its own that it is permitted to access a target or perform a sensitive operation. Permission is issued by the central Policy Enforcement Core based on actor identity, case, documented authority, mode, target scope, capabilities, and operation risk. A UI toggle or configuration file is not an authorization boundary.

## 2. Separate operating modes

| Mode | Purpose | Permitted operations | Prohibited operations |
|---|---|---|---|
| INVESTIGATION | authorized forensic work | import, supported acquisition, analysis, correlation, reporting | target exploitation, covert surveillance, protection bypass |
| LAB_RESEARCH | vulnerability research | laboratory testing and PoCs within isolated scope | access to investigative targets and production data |
| MAINTENANCE | local installation maintenance | verified updates, backups, diagnostics | acquisition and analysis outside the defined task |

Modes are not labels only. Each has separate permissions, data context, permitted modules, and audit. Mode transitions must be explicit and recorded.

## 3. Authorization context

A policy decision must evaluate at least:
- operator identity and role;
- active case and its state;
- documented authority and its validity period;
- target device/source identity and exact permitted scope;
- requested operation and its purpose;
- available capabilities and required permissions;
- INVESTIGATION / LAB_RESEARCH / MAINTENANCE mode;
- module state, signature/version, and approved capabilities;
- applicable time, data, and attempt limits.

Missing, invalid, or conflicting information results in denial of a sensitive operation. The system records the reason without collecting unnecessary sensitive content.

## 4. Scope enforcement

Scope must be machine-evaluable and bound to a specific authorization. For laboratory research it includes permitted devices, network segments or lab resources, test categories, time window, and limits. An out-of-scope target must be rejected before module execution. A module or command-line argument cannot expand its own scope.

## 5. Module isolation

Modules are registered through a manifest containing ID, version, publisher, package digest, required capabilities, permissions, input/output schemas, and declared side effects. Unknown or unverified modules are not executed.

Required isolation:
- separate working context and temporary data;
- explicit access only to assigned evidence and cases;
- no direct access to arbitrary filesystem paths or databases;
- bounded CPU, memory, time, and input/output size;
- no network communication in normal investigative mode unless separately approved;
- safe termination and cleanup of temporary data;
- audit of execution, module version, input references, outputs, and errors.

The specific sandbox technology remains open. A Python process or plugin is not considered security-isolated merely because it is a separate module or package.

## 6. Mode-confusion protection

- LAB_RESEARCH must not load active investigative databases as implicit input.
- INVESTIGATION must not execute laboratory exploits or PoCs.
- Laboratory datasets must be synthetic, public, or explicitly authorized.
- Data transfer between modes requires explicit export/import, review, and audit.
- Missing policy service, damaged manifest, or unknown state means fail-closed.

## 7. Audit events

Audit records actor, time, mode, case/lab context, module and version, requested operation, scope reference, policy decision, outcome, limitations, and evidence link. Audit must not contain secret keys or unnecessary private artifact content. Ordinary modules cannot rewrite audit records.

## 8. Testable acceptance conditions

- A UI bypass cannot bypass the policy gate.
- Invalid or expired authority blocks acquisition.
- An out-of-scope target is rejected before module execution.
- A laboratory module cannot access investigative cases without explicit controlled export.
- An unverified module is not executed.
- Authorization service failure results in denial, not approval.
- Each decision can be reconstructed from audit metadata.

## 9. Open decisions

Separate ADRs must determine the role/permission model, representation of legal authority, concrete process/OS sandbox, module signing, key management, and local administrator threat model.

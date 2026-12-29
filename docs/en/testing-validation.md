# AGRAT – Testing and Validation

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Quality: Verification" src="https://img.shields.io/badge/Quality-Verification-2563eb?style=flat-square"> <img alt="Scope: Defensive" src="https://img.shields.io/badge/Scope-Defensive-0e8a70?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [Data model](data-model.md) · [🇨🇿 Čeština](../cs/testing-validation.md)</p>

<p align="center"><b>Related decisions:</b> [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Version:** 0.1  
**Status:** DRAFT – quality and verification strategy  
**Scope:** desktop core, CLI, GUI, mobile adapters, acquisition, evidence, and analytical modules

## 1. Purpose

This document defines how AGRAT correctness, security, reproducibility, and evidence integrity are to be verified. The test strategy must verify not only that a feature returns an expected result, but also that failures, incomplete data, or insufficient permissions do not produce misleading conclusions.

No test result may be presented as proof of a device's absolute security or of complete data acquisition.

## 2. Core principles

- tests are repeatable and use versioned inputs and expected outputs;
- test data is synthetic, anonymized, or acquired with explicit authorization;
- tests must not use real personal data without a documented legal basis;
- every security-relevant test records the application version, environment, and result;
- failed, skipped, and not-run tests are distinct states;
- an unavailable capability or source must not be evaluated as PASS;
- analytical tests also examine false-positive and false-negative behavior;
- parser, rule, or schema changes require regression verification.

## 3. Testing layers

| Layer | Verification target | Typical methods |
|---|---|---|
| Unit | isolated logic | pytest, parameterized tests |
| Component | parsers, adapters, and services | controlled fixtures and interface mocks |
| Integration | service and SQLite interactions | transactional and integration tests |
| Contract | data formats and interfaces | Pydantic/JSON Schema, compatibility |
| End-to-end | user workflows | GUI and CLI scenarios |
| Security | permission boundaries and resilience | negative tests, fuzzing, dependency audit |
| Forensic integrity | preservation of originals and provenance | hash verification, audit reconstruction |
| Platform | OS and device differences | Windows/Android/iOS test matrix |

The test framework and exact tools will be confirmed in the technology and implementation plan. Mentioning pytest does not mean that the complete dependency set has already been approved.

## 4. Evidence-chain testing

At minimum, verify that:
- original content cannot be changed through ordinary analytical operations after ingestion;
- metadata and BLOB content are stored atomically, or incomplete ingestion is explicitly marked;
- a working copy has a traceable link to its original;
- every transformation records the tool, version, time, parameters, and result;
- export and import preserve identifiers and verifiable integrity;
- process interruption, insufficient storage, and database errors do not leave apparently complete evidence;
- backups are verifiably restorable and pass consistency checks after recovery.

The specific hash algorithm and cryptographic profile remain open decisions. Tests must be designed so that the algorithm can be changed without losing historical information about the method used.

## 5. Analytical module testing

Every parser and analytical rule must have:
- positive fixtures for expected findings;
- negative fixtures for similar but non-matching inputs;
- edge cases and malformed or incomplete inputs;
- tests for unknown versions and unsupported formats;
- measurement of false-positive and false-negative behavior where meaningful;
- provenance and reproducibility verification.

A match against an IOC, CVE, or behavioral rule must not be treated by a test as confirmation of compromise. Results must preserve the distinction between observation and interpretation.

## 6. Security testing

The test suite must cover:
- rejection of unauthorized operations through the Authorization Engine and target scope;
- inability to run laboratory tests against an investigative target without separate authorization;
- untrusted files, parser injection, path traversal, and resource-limit abuse;
- corrupted databases and interrupted transactions;
- safe handling of secrets, logs, and exports;
- module isolation and limits on access to case data;
- dependency checks and reproducible builds.

Active vulnerability testing is performed only in an authorized isolated laboratory. Test infrastructure must not enable targeting arbitrary public systems.

## 7. Platform and capability testing

Windows, Android, and iOS require a matrix of supported versions, devices, permissions, and available APIs. Tests must distinguish PASS, FAIL, UNKNOWN, and NOT ACCESSIBLE according to AGRAT's security model. Unavailable telemetry is not a negative finding.

Mobile tests must verify operation with a locked bootloader, without root/jailbreak, and without mandatory ADB/USB debugging. Optional adapters must not modify protected device components.

## 8. Release criteria

A release must not be considered ready if:
- a critical evidence-integrity or authorization defect remains unresolved;
- tests protecting original evidence fail;
- migrations or recovery may cause silent data loss;
- security restrictions can be bypassed through the GUI, CLI, or internal API;
- documentation and implementation disagree on security-relevant behavior;
- tests that were not run are reported as successful.

Specific code-coverage thresholds, performance limits, and supported platform matrices will be established before the first production release; coverage percentage alone is not a substitute for meaningful tests.

## 9. Test evidence and audit

Every test run must record the build/commit identifier, test-suite version, environment, time, input dataset, result, and relevant logs. Test outputs must be kept separate from investigative evidence and must not be accidentally imported into a case.

## 10. Open decisions

- test framework and CI strategy;
- required coverage and quality thresholds;
- platform test matrix and physical devices;
- fuzzing, static analysis, and dependency-audit tools;
- reproducible analytical fixture format;
- security review process before release.

## 11. Status

DRAFT 0.1. This document establishes testing principles and minimum verification areas. It does not claim that any implementation has been tested and does not define tools or thresholds that have not yet been approved.


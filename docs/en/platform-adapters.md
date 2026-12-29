# AGRAT – Mobile Platform Adapters

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Security](security.md) · [🇨🇿 Čeština](../cs/platform-adapters.md)</p>

---

**Version:** 0.1 · **Status:** DRAFT – platform specification · **Requirements:** R-001, R-002, R-003, R-004

## 1. Purpose

Define the boundaries of the Android and iOS adapters. Adapters expose only officially available capabilities explicitly permitted by the user or authorized operator. They are not tools for bypassing sandboxing, extracting hidden data, or compromising devices.

## 2. Shared adapter contract

Each adapter must provide:
- platform identity and adapter version;
- discovered model, OS/build version, and source for each value;
- capability list with state AVAILABLE, UNAVAILABLE, REQUIRES_PERMISSION, UNSUPPORTED, or UNKNOWN;
- required permissions and an explanation of their purpose;
- supported acquisition methods and expected output types;
- limitations by OS version, manufacturer, region, and device state;
- structured results, audit metadata, and explicit error states.

UNKNOWN is never treated as AVAILABLE. An adapter must not claim to have acquired data that the platform API did not provide.

## 3. Android adapter – Kotlin

The Android adapter is a purpose-built native layer for APIs that cannot be used safely or supportably from Python. It must respect the Android permission model, scoped storage, application sandbox, Verified Boot, and version-specific restrictions.

ADB/USB debugging is optional and requires explicit activation and consent. A companion application is also optional; installation must be visible and removable. Root, bootloader unlocking, exploitation, covert persistence, and protection bypass are prohibited.

## 4. iOS adapter – Swift

The iOS adapter is a purpose-built native layer for official iOS APIs and supported export/diagnostic mechanisms. It must respect sandboxing, entitlements, privacy permissions, application signing, and platform restrictions. It must not assume access to other applications' data, protected system areas, or internal diagnostic interfaces without official authorization.

Jailbreaking, security unlocking, covert profile installation, and bypassing system restrictions are outside AGRAT's scope.

## 5. Capability discovery

Discovery must be versioned and reproducible. Every value carries its source, discovery time, method, state, and any uncertainty. The distinction between “does not exist,” “API unsupported,” “not permitted by user,” and “cannot be determined” must be preserved.

The capability matrix must be maintained for specific combinations of platform, OS version, manufacturer/model, and connection method. A generic statement such as “Android supports” or “iOS supports” is insufficient.

## 6. Connection lifecycle

1. Identify platform and device without changing device configuration.
2. Show the operator identity, required permissions, and limitations.
3. Verify authority and scope.
4. Discover capabilities.
5. Build a plan using only available and permitted methods.
6. Execute selected acquisition and record denials or limitations.
7. Transfer output to Evidence Management.
8. Close the session correctly and record device state if the method changed it.

## 7. Security and privacy

The adapter acquires only data necessary for the defined purpose and scope. Sensitive values must not be written to ordinary logs. No automatic upload to remote services is allowed. Permissions must be minimal, revocable, and explained. The operator must see what will be acquired and the result, including what could not be acquired.

## 8. Acceptance conditions

- Baseline functionality does not require root, jailbreak, or bootloader unlocking.
- An unavailable API capability is displayed as unavailable, not as an empty success.
- Every acquired artifact has a source and acquisition provenance.
- Denied permission results in a limited result or denial, never a bypass.
- The capability matrix is tested against specific supported combinations.
- Adapter failure does not corrupt or overwrite original evidence.

## 9. Open decisions

ADRs must determine minimum supported Android/iOS versions, the first acquisition-method set, communication transport, distribution of any companion application, signing management, and test devices.

# ADR-001 – Target Platform Strategy

<p align="center"><img src="../../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Decision: Approved" src="https://img.shields.io/badge/Decision-Approved-2ea44f?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Project home](../../../README.en.md) · [Product scope](../product-scope.md) · [System components](../system-components.md) · [🇨🇿 Česká verze](../../cs/decisions/ADR-001-platform-strategy.md)

**Architecture decisions:** [ADR-001](ADR-001-platform-strategy.md) · [ADR-002](ADR-002-deployment-model.md) · [ADR-003](ADR-003-technology-foundation.md) · [ADR-004](ADR-004-evidence-storage.md) · [ADR-005](ADR-005-data-model.md)</p>

---

**Status:** APPROVED  
**Decision date:** 2026-12-29  
**Scope:** target mobile platforms and desktop environment

## Context

AGRAT needs to define the platforms it will support and the working environment used by analysts. This decision affects the application core, mobile adapters, user interface, and future distribution.

## Considered Mobile Support Options

- **A – Android-first:** Android is supported first, with iOS added in a later phase.
- **B – Android + iOS simultaneously:** both mobile platforms are target platforms from the beginning of the design.
- **C – Platform-independent Core first:** build a generic core first and add mobile adapters later.

## Mobile Support Decision

Option **B – Android + iOS simultaneously** was selected.

AGRAT will be designed for both platforms from the outset. Acquisition capabilities will be implemented through separate adapters and must not be assumed to be equivalent.

## Desktop Environment Decision

The user selected a **Windows desktop application with GUI and CLI**.

- The GUI will provide the primary working environment.
- The CLI will be part of the product and provide automation and scriptable operation.
- Both interfaces will use a shared application and analytical core.
- The specific UI framework, language, and distribution method were not decided by this ADR. The language and desktop GUI framework were subsequently approved in ADR-003; the distribution method remains open.

## Consequences

- The architecture must separate shared application services from platform-specific mobile adapters.
- Different Android and iOS security models and limitations must be considered.
- The GUI and CLI must not duplicate analytical logic.
- Platform support does not guarantee access to all data.
- The technology stack was subsequently approved in ADR-003. The implementation sequence and distribution method remain open decisions.

## Approval Status

The target platform and desktop application form decisions are approved. Implementation details remain open.

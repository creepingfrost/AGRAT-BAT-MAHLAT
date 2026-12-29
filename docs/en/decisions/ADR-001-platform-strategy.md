# ADR-001 – Target Platform Strategy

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

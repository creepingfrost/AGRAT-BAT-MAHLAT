# ADR-005 – Database Schema and Event Representation

<p align="center"><img src="../../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Decision: Proposed" src="https://img.shields.io/badge/Decision-Proposed-8957e5?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Project home](../../../README.en.md) · [Product scope](../product-scope.md) · [System components](../system-components.md) · [🇨🇿 Česká verze](../../cs/decisions/ADR-005-data-model.md)

**Architecture decisions:** [ADR-001](ADR-001-platform-strategy.md) · [ADR-002](ADR-002-deployment-model.md) · [ADR-003](ADR-003-technology-foundation.md) · [ADR-004](ADR-004-evidence-storage.md) · [ADR-005](ADR-005-data-model.md)</p>

---

**Status:** PROPOSED  
**Proposal date:** 2026-12-29  
**Scope:** AGRAT logical data model and the relationship between relational entities, events, evidence, and analytical correlations

## Context

ADR-003 approved SQLite as the local database technology. ADR-004 approved storing original evidence files and working copies as BLOBs directly in SQLite. However, the structure of metadata for cases, devices, acquisitions, evidence, events, and analytical relationships has not yet been defined.

AGRAT must support diverse data sources and formats, preserve provenance and integrity, and enable reproducible correlation without conflating original artifacts with analytical interpretations.

## Data Model Options Considered

### A – Strongly Relational Model

Domain entities and their attributes are represented primarily through fixed relational tables and columns.

**Advantages**
- strong integrity through primary and foreign keys;
- clear relationships and validation;
- predictable SQL queries and indexing.

**Disadvantages**
- adding new artifact types may require frequent schema changes;
- potentially large numbers of specialized tables and relationships;
- less convenient representation of heterogeneous and previously unknown attributes.

### B – Event-Centric Model

Events form the primary data structure. Other information is represented as sources, context, or relationships to events.

**Advantages**
- natural support for timelines and temporal correlation;
- straightforward extension with new event types;
- suitable foundation for sequence and temporal relationship analysis.

**Disadvantages**
- management of stable entities such as cases and devices may be less straightforward;
- querying the current state of entities can be more complex;
- an event-centric approach alone does not provide a sufficiently strong foundation for evidence management and provenance.

### C – Hybrid Relational-Event Model

The relational part manages stable domain entities and their integrity. The event part stores time-based events and their relationships to sources and evidence. The correlation part represents analytical relationships and conclusions separately from original data.

**Advantages**
- relational integrity for cases, devices, sources, acquisitions, and evidence;
- natural representation of events and timelines;
- flexibility for new sources and artifact types;
- clear separation of factual data, analytical findings, and hypotheses.

**Disadvantages**
- more complex design and maintenance;
- clear boundaries are required between entities, events, and analytical objects;
- careful indexing and consistency rules are necessary.

## Preliminary Recommendation

The preliminary relational-event foundation remains under consideration. The user has additionally selected a graph relationship layer on top of SQLite as the direction for relationship mapping.

Preliminary logical areas:
- case management and case scope;
- devices and their technical profiles;
- data sources and acquisition runs;
- evidence, BLOB content, and working copies;
- events and their attributes;
- correlations and event membership in correlations;
- analysis runs and findings;
- audit records and reports.

This decomposition is conceptual. It is not an approved table list or final database schema.

## Event Attribute Representation – User-Selected Direction

For events with different attribute structures, the user selected a **hybrid representation approach**:

- common and required event properties will be stored in relational columns;
- attributes specific to individual event types will be stored in a JSON document;
- attributes that become important for frequent analytical queries may later be materialized into dedicated indexed columns or supporting relational structures;
- JSON attribute structures must be validated against a versioned schema for the relevant event type;
- original extracted values and normalized analytical values must be distinguishable and traceable to their source.

Examples of common relational event properties:
- event and case identifiers;
- event type;
- original timestamp value and time zone;
- normalized timestamp and precision;
- reference to the source and evidence;
- validation state and parser version.

JSON attributes may contain, for example, Bluetooth device properties, GPS coordinates, call metadata, or specific system attributes. These examples do not define final data contracts.

The user selected this direction during the ADR-005 discussion on 2026-12-29. **This does not constitute approval of the entire hybrid database model or the final schema.**

## Record Identification – User-Selected Direction

The user selected a **hybrid identification model: internal integer IDs and external UUIDs**.

- SQLite will use an internal integer primary key for efficient local relationships and indexing.
- Records that need to be uniquely referenceable outside a specific database will also have a UUID.
- External references, exports, imports, and data exchange between tools will use UUIDs rather than internal integer IDs.
- A UUID must be created when a record is created and remain stable throughout its lifecycle.
- A database uniqueness constraint must prevent duplicate UUIDs.
- Imports must preserve existing UUIDs and handle collisions safely; they must not automatically overwrite an existing record.
- Internal IDs must not be treated as globally unique identifiers or used as permanent external references.

This approach is intended for core domain and analytical records that require stable external identity. The specific entity coverage, UUID format, and import/export rules will be refined during schema design.

The user selected this option on 2026-12-29. This establishes the selected identification direction; it does not approve the complete database schema or ADR-005 as a whole.

## Graph Relationship Model – User-Selected Direction

The user selected **option 3 – a graph model on top of SQLite** for mapping relationships among entities, events, evidence, and analytical findings.

The graph will be a first-class logical layer in AGRAT, but it will not require a separate graph database. SQLite remains the single primary data container under ADR-002 and ADR-004. Relational entities and events remain the authoritative records; the graph layer represents and exposes relationships across them.

### Logical Principle

- **Nodes:** reference existing entities and records, such as persons, devices, accounts, locations, events, evidence, sources, acquisitions, and analytical findings.
- **Edges:** express typed relationships between two nodes, such as "observed together", "derived from", "temporally related", "uses device", or "supported by evidence".
- **Relationship properties:** may carry temporal validity, direction, source, derivation method, confidence, verification state, and a reference to supporting evidence.
- **Provenance:** every analytically created edge must be traceable to its supporting artifacts, rule, or analysis run.
- **Identity:** nodes reference stable UUIDs of their underlying records; internal integer IDs remain local implementation identifiers.

The specific physical tables and normalization of nodes and edges have not yet been approved. The graph layer must not create an uncontrolled second copy of evidence data or replace relational integrity for core entities.

### Analytical and Visualization Layer

The GUI is intended to provide an interactive relationship explorer inspired by the mapping approach used by Obsidian:

- nodes and edges will be visually distinguished by type;
- users will be able to select a node and expand its direct or multi-hop neighbors;
- the graph will support filtering by relationship type, source, time, case, and verification state;
- selecting a node will reveal its provenance, related evidence, and analytical explanation;
- users will be able to move between the graph, timeline, and evidence detail.

The graph is an analytical projection over recorded data, not independent evidence. Visual proximity between nodes must not be interpreted as proof of causation, identity, ownership, or physical presence. Hypotheses and unconfirmed relationships must be distinguishable from verified factual links.

The user selected this option on 2026-12-29. This establishes the architectural direction; the specific database schema, graph traversal algorithms, and visualization technology remain open.

## Principles the Final Design Must Preserve

- Every event must be traceable to a specific source and evidence artifact, where one exists.
- Original timestamp values must not be overwritten by normalized values.
- Unknown or unavailable attributes must not be interpreted as zero or false values.
- Analytical correlations and hypotheses must not modify original events.
- Parser and attribute-schema versions must be recorded.
- Database relationships must respect case isolation.
- JSON must not replace relational relationships for core entities.

## Questions Outside the Scope of This Proposal

This proposal does not yet determine:
- the final list of tables, columns, primary keys, and foreign keys;
- specific JSON schemas for individual event types;
- indexing strategy for JSON attributes;
- timestamp normalization and precise representation of uncertainty;
- database migrations and parser-version compatibility;
- retention, deletion, and export rules;
- specific SQLite pragmas, WAL mode, and BLOB size limits.

## Status

**PROPOSED** – the hybrid relational-event model is recommended for discussion. The user selected hybrid event attribute representation, a hybrid integer-ID/UUID identity strategy, and a graph relationship layer over SQLite. The complete data model and final schema have not yet been approved.

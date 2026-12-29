# AGRAT – Data Model

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Data: Hybrid model" src="https://img.shields.io/badge/Data-Hybrid_model-2563eb?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Evidence](evidence-management.md) · [Correlation](correlation-engine.md) · [🇨🇿 Čeština](../cs/data-model.md)</p>

<p align="center"><b>Architecture decisions:</b> [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Version:** 0.1  
**Status:** DRAFT – logical data model  
**Authoritative decisions:** ADR-004 and ADR-005

## 1. Purpose and boundaries

This document describes AGRAT's logical data domains and their relationships. It does not replace ADR-005 or approve the final database schema. SQLite remains the single primary case data container; binary evidence content is stored as BLOBs under ADR-004.

## 2. Core principles

- original evidence content is separate from normalized and analytically derived data;
- stable external UUIDs are used for references and exchange, while internal INTEGER IDs serve local relational links;
- relational entities remain authoritative records;
- events use common relational attributes and versioned JSON attributes specific to each event type;
- the graph layer represents relationships over existing records, not a second database;
- every derived value and analytical relationship has provenance;
- unknown, missing, and unavailable values must not be conflated with zero or a negative finding.

## 3. Logical data domains

| Domain | Purpose | Example records |
|---|---|---|
| Case Management | case identity and scope | case, status, authorization |
| Entities | stable domain objects | person, device, account, location |
| Sources & Acquisition | data origin and acquisition | source, adapter, acquisition run |
| Evidence | evidence content and lifecycle | original, working copy, manifest |
| Events | time-anchored observations | system event, call metadata |
| Intelligence | normalization and analytical outputs | artifact, IOC match, finding |
| Correlation Graph | typed relationships | node, edge, derived link |
| Audit & Reporting | operation history and outputs | audit event, report |

These are logical domains, not an approved table inventory.

## 4. Record identification

The selected hybrid direction uses an internal SQLite integer primary key and a stable external UUID. The internal ID is optimized for local relationships and indexes; it must not be used as a persistent identifier in exports or across databases.

A UUID is created when a record is created, remains stable, and has its uniqueness enforced by the database. Imports preserve UUIDs. Collisions must be handled safely and explicitly; the system must not automatically overwrite an existing record.

## 5. Events and attributes

The selected hybrid approach separates:
- common mandatory event properties in relational columns;
- event-type-specific attributes in a versioned JSON document;
- frequently queried attributes that may later be materialized into indexed columns or supporting relational structures.

JSON attributes must be validated against a versioned schema for the event type. Original extracted values and normalized values must be distinguishable and traceable to their source. Schema changes must not retroactively alter the meaning of historical records.

## 6. Graph layer

The graph layer is a logical projection over relational entities and events. Nodes reference existing records through UUIDs. Edges are typed and may carry temporal validity, direction, source, derivation method, verification state, and a reference to supporting evidence.

Every analytically created edge must have provenance. The graph must not duplicate BLOB content or replace relational integrity. The exact classification of uncertain relationships remains an open part of ADR-005.

## 7. Provenance and derived data

Every analytical output must make it possible to trace input evidence, acquisition runs, parser and version, output schema, rules and their version, processing time, and known limitations. Reprocessing must not overwrite an older result; it creates a new derived version.

## 8. Integrity and consistency

Database transactions must preserve consistency between metadata and BLOB content. An incomplete ingest must not be presented as completed evidence. Foreign keys, UUID uniqueness, and validation rules must be enforced at the data layer, not only in the GUI.

## 9. Open decisions

The final table and relationship schema, migrations, indexes, retention rules, JSON schemas, deduplication, BLOB limits, uncertainty classification, encryption, and key management remain open. Binding choices are recorded in ADRs and then synchronized into this document.

## 10. Status

DRAFT 0.1. This document summarizes selected data-model directions, but ADR-005 remains PROPOSED and the final schema has not been approved.


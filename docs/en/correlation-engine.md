# AGRAT – Correlation Engine

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Module: Correlation" src="https://img.shields.io/badge/Module-Correlation-7c3aed?style=flat-square"> <img alt="Storage: SQLite" src="https://img.shields.io/badge/Storage-SQLite-003b57?style=flat-square"> <img alt="Graph: Logical layer" src="https://img.shields.io/badge/Graph-Logical_layer-0e8a70?style=flat-square"></p>

<p align="center">[← Project home](../../README.en.md) · [Architecture](architecture.md) · [Intelligence](intelligence-engine.md) · [Evidence](evidence-management.md) · [🇨🇿 Čeština](../cs/correlation-engine.md)</p>

<p align="center"><b>Architecture decisions:</b> [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Version:** 0.1  
**Status:** DRAFT – logical design  
**Primary responsibility:** linking entities, events, artifacts, and analytical findings while preserving provenance and uncertainty

## 1. Purpose

The Correlation Engine connects information from multiple lawfully acquired sources into temporal, relational, and contextual associations. It uses relational data and the logical graph layer over SQLite described by the direction selected in ADR-005.

The graph is an analytical projection of relationships, not independent evidence. Node proximity, edge count, or visual connection density alone do not prove identity, ownership, causation, or physical presence.

## 2. Responsibilities

- link records through stable external UUIDs;
- create typed relationships among persons, devices, accounts, locations, events, and evidence;
- compare time intervals and timelines from different sources;
- identify matches, contradictions, duplicates, and missing context;
- record provenance for every derived relationship;
- expose a graph, timeline, and relationship explanation to the analyst;
- support reproducible recalculation of correlations.

The engine must not automatically merge entities solely because of a similar name, identifier, temporal proximity, or one shared property.

## 3. Logical flow

```mermaid
flowchart TD
    INPUT[Normalized events and findings] --> ID[Candidate entity identification]
    ID --> RULE[Rules and temporal correlation]
    RULE --> CAND[Proposed relationships]
    CAND --> PROV[Provenance and supporting material]
    PROV --> REVIEW[Analyst review]
    REVIEW --> GRAPH[Logical graph layer]
    GRAPH --> VIEW[Graph / timeline / detail]
    REVIEW --> AUDIT[Decision audit]
```

Automated steps may propose a candidate relationship. Confirmation, rejection, or a change in analytical state must be recorded separately, including the author or process and the reason.

## 4. Graph model

ADR-005 establishes the direction of a graph layer over SQLite:
- a node references an existing entity or record through a stable UUID;
- an edge represents a typed relationship between two nodes;
- an edge may contain temporal validity, direction, source, derivation method, verification state, and an evidence reference;
- every analytically created relationship must have provenance;
- relational records remain authoritative, and the graph must not create an uncontrolled second copy of evidence content.

This document does not pre-empt the specific tables, indexes, traversal algorithms, or visualization technology.

## 5. Temporal correlation

A timeline must preserve the original time value, time zone or the fact that it is unknown, normalized time, precision, and conversion method. The system must distinguish an exact timestamp, an interval, an estimate, and a time with an unknown zone.

Temporal proximity may generate a candidate relationship, but it does not prove causation. Device clock drift, synchronization delay, and incomplete logs must be recorded as limitations.

## 6. Provenance, state, and uncertainty

Every edge and derived relationship must reference supporting artifacts, a rule, or an analytical run. It must be possible to determine why a relationship was created, which data supports it, which data contradicts it, and which assumptions were used.

ADR-005 has not yet approved the final classification of uncertain relationships. Until that decision is approved, this document does not define a final scale or automatic thresholds. At minimum, the user interface must distinguish a verified fact, an analytical proposal, and a refuted relationship; exact states and their meaning will be synchronized with ADR-005.

## 7. Analytical interface

The graph explorer should support:
- filtering by node and edge type, source, time range, and case;
- expanding direct and multi-hop neighbors;
- displaying provenance and supporting evidence;
- navigation between graph, timeline, and record details;
- distinguishing confirmed records, proposals, and refuted relationships;
- exporting a view with an explanation of its filters and limitations.

Node positioning is a visualization aid only. It must not imply causality or evidentiary strength.

## 8. Performance and consistency

Graph queries must be bounded by case scope, traversal depth, and the number of returned nodes. Calculations must be deterministic or record their random and configuration parameters. Changes to source data or rules must make stale derived relationships identifiable and allow a new result version to be created safely.

## 9. Open decisions

- final classification of uncertain relationships in ADR-005;
- schema for nodes, edges, and their properties;
- indexing and graph query strategy in SQLite;
- entity deduplication and conflict resolution;
- temporal correlation algorithms and their parameters;
- visualization, graph limits, and analytical-view export.

## 10. Status

DRAFT 0.1. This document follows the graph-layer direction approved in ADR-005 but does not pre-empt its unresolved details or the final uncertainty classification.


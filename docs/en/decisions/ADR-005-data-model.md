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


## Multi-Level Assessment of Uncertain Relationships – User-Selected Direction

The user selected **option 3 – multi-level relationship assessment**. Every analytically derived edge must have an explicit assessment level, rationale, and traceable provenance. The assessment expresses the strength of current support for a precisely scoped claim; it is not a mathematical probability, legal conclusion, or automatic proof of fact.

### Assessment Levels

1. **Confirmed (CONFIRMED)**
   - Available material directly and sufficiently supports the precisely defined claim.
   - The provenance, integrity, context, and relevant temporal information of the supporting material have been reviewed.
   - Material alternative interpretations and known contradictions have been considered.
   - Confirmation must be limited to what the material actually establishes. For example, confirmation of co-occurrence does not by itself establish ownership, identity, or causation.
   - The record must identify who, or which approved analytical process, confirmed the relationship and which supporting material was considered.

2. **Strongly supported (STRONGLY_SUPPORTED)**
   - Multiple relevant items of material, or one exceptionally direct and verifiable trace, provide strong support for the claim.
   - The material is consistent and its provenance is sufficiently understood.
   - A material limitation, unverified assumption, or alternative explanation remains and prevents the relationship from being marked CONFIRMED.
   - The record must state precisely what is still missing for confirmation.

3. **Probable (PROBABLE)**
   - Available material supports the claim more strongly than competing explanations, but the support is not decisive.
   - Gaps in coverage, attribution, temporal placement, or source independence remain.
   - The conclusion must be presented as a working analytical interpretation, not an established fact.
   - The most important alternative hypotheses and ways to test them must be documented.

4. **Weak (WEAK)**
   - Only limited, indirect, incomplete, or ambiguous indications are available.
   - The material may justify an investigative question or further verification, but it is insufficient on its own for a firm conclusion.
   - A weak relationship must not be reported as fact or used as the sole basis for a consequential claim.
   - The rationale for proposing the relationship and the missing information must be explicit.

5. **Refuted (REFUTED)**
   - Available verifiable material contradicts or disproves the precisely formulated claim within a defined scope and time period.
   - The record is not deleted. It remains available together with its original rationale, refuting material, author or analysis run, and change timestamp.
   - Refuting a relationship for one time interval or interpretation does not automatically refute a broader or differently scoped relationship.
   - If later material changes the conclusion, a new versioned revision is created; the history of the previous refutation remains traceable.

### Required Assessment Record

Every relationship must carry at least:
- a uniquely identifiable, precisely worded claim and relationship type;
- identifiers of both endpoint nodes and relationship direction where semantically relevant;
- the current assessment level and review state;
- an explanation for the assigned level, including claim scope and limitations;
- references to supporting and contradictory evidence artifacts, events, and sources;
- provenance for each item of material and whether it is an original observation, extracted value, or analytically derived value;
- the method, rule, parser or analytical-module version, and analysis-run identifier used;
- creation and last-review timestamps, author, or responsible process;
- known alternative hypotheses, unresolved contradictions, and recommended further verification.

A numeric confidence value alone is insufficient. If a numeric score is introduced later, its methodology, calibration, limitations, and version must be documented separately. It must not automatically replace human review or be presented as a statistical probability without a validated model.

### Separation of Different Kinds of Certainty

AGRAT must not collapse the following distinct questions into one score:
- **Claim support:** how strongly the material supports the specific relationship.
- **Material quality and integrity:** whether an artifact is readable, complete, authentic, and properly acquired.
- **Source independence:** whether multiple sources represent genuinely independent observations or copies of the same original information.
- **Temporal certainty:** how precisely the relationship's period of validity can be established and what time deviation applies.
- **Attribution certainty:** whether a source, account, device, or person can be attributed to a specific subject.
- **Human review state:** whether the result is awaiting review, has been reviewed, or has been challenged.

High artifact integrity does not automatically mean that its interpretation is correct. Multiple records derived from one source must not be counted as multiple independent confirmations.

### Contradictions and Alternative Explanations

- Supporting and contradictory material must both be retained and presented; the system must not select only information that supports the current hypothesis.
- A contradiction must not be resolved automatically by record count, module score, or import order.
- The analyst must record whether a contradiction may arise from different time scopes, identity attribution, source quality, duplication, parser error, or an unknown cause.
- If a contradiction cannot be explained, the assessment must remain appropriately lower or explicitly unresolved.
- The system must allow competing hypotheses to be created over the same material without modifying original evidence.


### Multi-Source Support and Contradictory Evidence

A single analytical relationship may be supported by any number of recorded items of material and may simultaneously have material associated with it that contradicts the claim. Supporting and contradictory material must be represented as separate, explicitly typed links to the analytical claim; they must not be collapsed into one undifferentiated list.

#### Material Roles

Each link between a claim and an item of material must identify its role at least as:
- **Supporting (SUPPORTING):** the material supports the entire claim or a precisely scoped part of it.
- **Contradicting (CONTRADICTING):** the material conflicts with the claim or a specific part of it.
- **Contextual (CONTEXTUAL):** the material helps interpret the claim but does not directly confirm or refute it.
- **Inconclusive (INCONCLUSIVE):** the material has been reviewed, but its impact on the claim is not decisive or cannot be determined.

A role applies to a particular claim and its scope, not to evidence in the abstract. The same artifact may support one hypothesis, contradict another, and provide context for a third. The analyst must record which precise part of the claim the material affects.

#### Separate Record for Each Item of Material

Each link between material and a claim must preserve:
- the claim UUID and material UUID;
- the material role and a precise description of what it supports or challenges;
- a reference to the relevant artifact section, event, byte range, record, or time interval, where available;
- the original source, acquisition, and provenance;
- relationships to other material, including possible duplication or shared origin;
- analytical rationale for relevance and interpretation limits;
- author or analysis run, time of association, and change history;
- review state and any objections.

Associating material with a claim must not modify the original evidence BLOB or its integrity metadata. The association is an analytical record and must be versioned and auditable.

#### Source Independence and Dependency

AGRAT must distinguish the number of items of material from the number of independent sources. If multiple records originate from one database, synchronized copies, the same device, the same logging process, or one original observation, they must not automatically be treated as independent corroboration.

The system should allow the following to be recorded:
- known common origin or derivation of one item from another;
- probable dependency where it cannot be fully verified;
- independent origin where it is substantiated;
- unknown independence where available data is insufficient.

Unknown independence must not be interpreted as confirmed independence. AGRAT must not mechanically add supporting items or count their quantity as an automatic trust score.

#### Conflict Assessment

When both supporting and contradicting material exists, the system must:
- retain all material and its assigned role;
- show which precise parts of the claim each item supports or challenges;
- flag unresolved conflict and prevent it from being hidden by an aggregate score;
- allow the analyst to record an explanation for the conflict, such as a different time period, a different identifier, duplication, parser error, or different context;
- preserve alternative hypotheses and allow them to be compared against the same sources;
- require a rationale for changing the assessment level when supporting or contradictory material changes materially.

The presence of one contradicting item does not automatically make a relationship REFUTED. Likewise, a large number of supporting items does not automatically make it CONFIRMED. Relevance, quality, independence, scope, provenance, and the explanation of contradictions are decisive.

#### Presentation and Export

The relationship detail must provide separate views of supporting, contradicting, contextual, and inconclusive material. For each item, users must be able to open the original recorded artifact or an appropriately controlled excerpt and inspect its acquisition and provenance links.

The graph may summarize the existence of supporting and contradicting material, but it must not conceal their content or conflict. Exports and reports must preserve material roles, references, rationale, known dependencies, and unresolved contradictions. A summary must not replace access to the individual items.

### Lifecycle and Audit

- A newly created analytical relationship starts as an unverified candidate; it must never be implicitly treated as confirmed.
- Every change to the assessment level, claim wording, supporting material, or rationale creates an auditable revision.
- Previous revisions must not be overwritten or deleted.
- Automated modules may propose an assessment level and rationale, but their output must be marked as machine-proposed.
- Transition to CONFIRMED requires an explicit approved review. An automated calculation must not perform this transition on its own.
- Refuted relationships remain available for audit and must not be reactivated without a new revision and new supporting material.
- A change to an analytical rule or parser must not silently overwrite an earlier result; a new run creates a new output linked to the earlier one.

### Graph and Report Presentation

- The graph must distinguish assessment levels using more than color alone, such as text labels or another accessible visual indicator.
- Filters must allow individual levels and unresolved contradictions to be shown or hidden.
- Selecting an edge must expose its claim, rationale, material, contradictions, provenance, temporal validity, and revision history.
- Refuted relationships should be visually subdued in the default view, not removed from the record.
- Exports and reports must preserve the textual assessment level, its meaning, and its limitations; color or graph position alone is insufficient.
- Visual proximity, the number of neighboring nodes, and graph path length must never increase an assessment level by themselves.

### Interpretation Limits

The levels are an analytical mechanism for transparently expressing the degree of support. They are not legal categories, automatic determinations of guilt, identity, or ownership, and they are not universally calibrated probabilities. Every claim must be assessed within its specific context, scope, time period, and the limitations of available data.

The user selected this option on 2026-12-29. This selection approves the multi-level approach and the assessment principles above as the design direction. **It does not automatically approve all of ADR-005, the physical database schema, a specific scoring algorithm, or automated decision-making.**

## Color Semantics for Analytical Outputs – User-Approved Direction

AGRAT will use a consistent semantic color system to improve orientation across the relationship graph, timeline, finding lists, evidence details, CLI, and exported reports. Color is a supplementary visual cue; it must never replace a textual state, explanation, or provenance.

### Relationship Assessment Levels

| Level | Default color | Meaning |
|---|---|---|
| `CONFIRMED` | Green `#16845B` | Confirmed relationship within a precisely defined scope |
| `STRONGLY_SUPPORTED` | Blue `#2878C8` | Strongly supported relationship |
| `PROBABLE` | Orange `#D99A20` | Probable, still provisional analytical conclusion |
| `WEAK` | Neutral gray `#788493` | Weak or limited support |
| `REFUTED` | Red `#C44848` | Refuted claim within the specified scope |

These are default semantic colors, not immutable colors for a particular widget. The GUI must map them to appropriate foreground, background, border, and state treatments for both light and dark themes. Text and meaningful graphical contrast must be checked against the applicable accessibility requirements before the design system is finalized for implementation.

### Evidence Material Roles

The role of material in relation to a specific claim is a separate dimension and must not be confused with the relationship assessment level:

| Role | Visual cue |
|---|---|
| `SUPPORTING` | Green `+` symbol and text label |
| `CONTRADICTING` | Red `−` symbol and text label |
| `CONTEXTUAL` | Blue `i` symbol and text label |
| `INCONCLUSIVE` | Neutral `?` symbol and text label |

A material-role color must not override the color or meaning of the relationship assessment level. For example, a `PROBABLE` relationship may have both supporting and contradicting material. Contradiction must remain visible and must not be hidden by an aggregate score.

### Usage and Accessibility Rules

- Color must never be the sole means of encoding information. Every state must also have a readable text label and, where appropriate, a symbol, shape, pattern, or other non-color distinction.
- A legend must be available in the graph, timeline, lists, details, and reports wherever color differentiation is used.
- Color differentiation must remain understandable in grayscale print and for common forms of color-vision deficiency.
- Unknown, unavailable, or unevaluated data must use a neutral presentation and an explicit textual state; it must not be visually confused with `WEAK`, `REFUTED`, or a safe result.
- Conflicts between material items must be recognizable without color, for example through a separate conflict indicator and the number/type of material items.
- CLI colors must be used only where supported by the terminal. Output must respect no-color mode, such as `NO_COLOR`, redirection to a file, and non-interactive execution.
- Exports must preserve textual values and the legend; color must not be the only information carried into PDF or another format.
- Colors must not express a legal conclusion, degree of guilt, or automatic certainty beyond the defined level of support for the claim.

The user approved this visual direction on 2026-12-29. Approval covers the semantic distinctions and the default palette above; it does not approve the complete design system, final contrast tokens, a specific GUI widget, or implementation.

## Analytical Conclusion History and Evidence Snapshots – User-Selected Direction

To preserve the development of an analytical conclusion, the user selected a combination of **immutable conclusion revisions and separate evidence snapshots**.

A conclusion revision and its evidence snapshot are related but distinct records:

- A **conclusion revision** captures the exact claim wording, assessment level, rationale, author or analysis run, and creation time.
- An **evidence snapshot** captures the exact set of material and its analytical associations used by that revision.

### Revision Rules

- Any change to the claim wording, assessment level, rationale, or set of material that affects the conclusion creates a new revision.
- An existing revision is never overwritten or deleted. A new revision follows it while preserving the history of the previous assessment.
- Each revision must record its author or identifiable analytical process, creation time, reason for the change, and the analytical-method version used.
- An automatically created revision must be identified as the output of a specific analysis run. An automated run must not transition a claim to CONFIRMED on its own.
- The current view of a conclusion is derived from the latest valid revision; it must not replace or conceal earlier revisions.

### Evidence Snapshot Contents

A snapshot must make it possible to determine what information was available to the analyst when a particular revision was created. It must therefore preserve at least:

- the conclusion revision identifier and snapshot identifier;
- references to the specific evidence artifacts, events, and sources;
- the role of each item (SUPPORTING, CONTRADICTING, CONTEXTUAL, INCONCLUSIVE);
- the precise scope of the material, such as a record reference, artifact section, byte range, or time interval, where available;
- provenance known at the time, acquisition references, and available information about source origin or dependency;
- the rationale for the material's relevance and its limitations;
- parser, schema, and analytical-method versions involved in producing the material, where relevant;
- snapshot creation time and whether any material was unavailable, incomplete, or unevaluated.

The snapshot captures the state of analytical associations at the time the revision is created. A later addition, removal, or change of a material role must not retroactively alter an earlier snapshot; it must be reflected in a new revision and a new snapshot.

### Relationship to Original Evidence

- A snapshot does not store a second copy of an evidence BLOB. It references the already recorded original evidence using its stable identifier.
- References must make the specific evidence and its provenance traceable. If material has versioned analytical metadata or extraction results, the snapshot must reference the relevant specific version rather than only a mutable current state.
- Later analysis, re-parsing, or metadata changes must not change the contents of an existing snapshot.
- A snapshot is not independent evidence and does not confirm that an interpretation is correct. It records which material and then-recorded associations were used for a particular analytical conclusion.
- Retention and possible deletion of evidence data must be addressed separately. Removal or unavailability of referenced evidence must not be presented as if the snapshot still allowed that evidence to be reviewed.

### Example Lifecycle

1. The first revision assesses a relationship as PROBABLE and creates a snapshot of the supporting and contradictory material then available.
2. A new contradictory item of evidence is added later. The original snapshot remains unchanged.
3. The analyst creates a new revision with a WEAK assessment and a new snapshot that includes the new material.
4. After further verification, another revision is created with an updated assessment and its own snapshot.

This makes it possible to reconstruct not only the current conclusion, but also the set of material and rationale behind each earlier revision.

The user selected this direction on 2026-12-29. The selection approves the principle of immutable revisions and separate evidence snapshots; **it does not approve specific physical tables, the database schema, a versioning algorithm, or evidence retention and deletion rules.**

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

**PROPOSED** – the hybrid relational-event model is recommended for discussion. The user selected hybrid event attribute representation, a hybrid integer-ID/UUID identity strategy, a graph relationship layer over SQLite, and immutable revisions with separate evidence snapshots. The complete data model and final schema have not yet been approved.

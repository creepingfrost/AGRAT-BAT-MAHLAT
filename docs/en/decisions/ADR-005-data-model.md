# ADR-005 – Database Schema and Event Representation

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

## Grafový model vztahů – uživatelem zvolený směr

Pro mapování vztahů mezi entitami, událostmi, důkazy a analytickými nálezy byla zvolena **varianta 3 – grafový model nad SQLite**.

Graf bude první třídou logickou vrstvou AGRAT, ale nebude vyžadovat samostatnou grafovou databázi. SQLite zůstává jediným primárním datovým kontejnerem podle ADR-002 a ADR-004. Relační entity a události zůstávají autoritativními záznamy; grafová vrstva nad nimi reprezentuje a zpřístupňuje vztahy.

### Logický princip

- **Uzly (nodes):** odkazují na existující entity a záznamy, například osoby, zařízení, účty, lokality, události, důkazy, zdroje, akvizice a analytické nálezy.
- **Hrany (edges):** vyjadřují typovaný vztah mezi dvěma uzly, například „pozorováno společně“, „odvozeno z“, „časově souvisí“, „používá zařízení“ nebo „je podloženo důkazem“.
- **Vlastnosti vztahu:** mohou nést časovou platnost, směr, zdroj, metodu odvození, míru jistoty, stav ověření a odkaz na důkazní podklad.
- **Provenience:** každá analyticky vytvořená hrana musí být dohledatelná k podkladovým artefaktům, pravidlu nebo analytickému běhu, který ji vytvořil.
- **Identita:** uzly odkazují na stabilní UUID příslušných záznamů; interní číselná ID zůstávají lokální implementační identifikátory.

Konkrétní fyzické tabulky a normalizace uzlů a hran zatím nejsou schváleny. Grafová vrstva nesmí vytvářet druhou, nekontrolovanou kopii důkazních dat ani nahrazovat relační integritu klíčových entit.

### Analytická a vizualizační vrstva

GUI má nabídnout interaktivní průzkumník vztahů inspirovaný způsobem mapování v aplikaci Obsidian:

- uzly a hrany budou vizuálně odlišeny podle typu;
- uživatel bude moci vybrat uzel a rozbalit jeho přímé nebo vícestupňové sousedy;
- graf bude možné filtrovat podle typu vztahu, zdroje, času, případu a stavu ověření;
- výběr uzlu zobrazí jeho původ, související důkazy a analytické vysvětlení;
- uživatel bude moci přecházet mezi grafem, časovou osou a detailem důkazu.

Graf je analytickou projekcí nad evidovanými daty, nikoli samostatným důkazem. Vizuální blízkost uzlů nesmí být interpretována jako důkaz příčinnosti, totožnosti, vlastnictví nebo fyzické přítomnosti. Hypotézy a nepotvrzené vztahy musí být odlišitelné od potvrzených faktických vazeb.

Tuto variantu uživatel zvolil dne 2026-12-29. Jde o zvolený architektonický směr; konkrétní databázové schéma, algoritmy průchodu grafem a technologie vizualizace zůstávají otevřené.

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

# AGRAT – Correlation Engine

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Module: Correlation" src="https://img.shields.io/badge/Module-Correlation-7c3aed?style=flat-square"> <img alt="Storage: SQLite" src="https://img.shields.io/badge/Storage-SQLite-003b57?style=flat-square"> <img alt="Graph: Logical layer" src="https://img.shields.io/badge/Graph-Logical_layer-0e8a70?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Intelligence](intelligence-engine.md) · [Evidence](evidence-management.md) · [🇬🇧 English](../en/correlation-engine.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Verze:** 0.1  
**Stav:** DRAFT – logický návrh  
**Primární odpovědnost:** propojení entit, událostí, artefaktů a analytických nálezů při zachování provenience a nejistoty

## 1. Účel

Correlation Engine propojuje informace z více oprávněně získaných zdrojů do časových, relačních a kontextových souvislostí. Využívá relační data a logickou grafovou vrstvu nad SQLite podle směru zvoleného v ADR-005.

Graf je analytická projekce vztahů, nikoli samostatný důkaz. Samotná blízkost uzlů, počet hran nebo vizuální hustota spojení neprokazují totožnost, vlastnictví, příčinu ani fyzickou přítomnost.

## 2. Odpovědnosti

- propojovat záznamy přes stabilní externí UUID;
- vytvářet typované vztahy mezi osobami, zařízeními, účty, lokalitami, událostmi a důkazy;
- porovnávat časové intervaly a časové osy z různých zdrojů;
- vyhledávat shody, rozpory, duplicity a chybějící kontext;
- zaznamenávat provenienci každého odvozeného vztahu;
- zpřístupnit analytikovi graf, časovou osu a vysvětlení vztahů;
- podporovat reprodukovatelné přepočítání korelace.

Engine nesmí automaticky slučovat entity pouze na základě podobného jména, identifikátoru, časové blízkosti nebo jediné společné vlastnosti.

## 3. Logický tok

```mermaid
flowchart TD
    INPUT[Normalizované události a nálezy] --> ID[Identifikace kandidátních entit]
    ID --> RULE[Pravidla a časové korelace]
    RULE --> CAND[Navržené vztahy]
    CAND --> PROV[Provenience a podklady]
    PROV --> REVIEW[Analytická kontrola]
    REVIEW --> GRAPH[Logická grafová vrstva]
    GRAPH --> VIEW[Graf / časová osa / detail]
    REVIEW --> AUDIT[Audit rozhodnutí]
```

Automatické kroky mohou navrhnout kandidátní vztah. Potvrzení, odmítnutí nebo změna analytického stavu musí být samostatně zaznamenána včetně autora nebo procesu a důvodu.

## 4. Model grafu

ADR-005 stanoví směr grafové vrstvy nad SQLite:
- uzel odkazuje na existující entitu nebo záznam přes stabilní UUID;
- hrana představuje typovaný vztah mezi dvěma uzly;
- hrana může obsahovat časovou platnost, směr, zdroj, metodu odvození, stav ověření a odkaz na důkaz;
- každý analyticky vytvořený vztah musí mít provenienci;
- relační záznamy zůstávají autoritativní a graf nesmí vytvářet nekontrolovanou druhou kopii důkazního obsahu.

Konkrétní tabulky, indexy, algoritmy průchodu a vizualizační technologii tento dokument nepředjímá.

## 5. Časová korelace

Časová osa musí uchovávat původní časovou hodnotu, časovou zónu nebo informaci o její neznalosti, normalizovaný čas, přesnost a metodu převodu. Systém musí rozlišovat přesný čas, interval, odhad a čas bez známé zóny.

Časová blízkost může vytvořit kandidátní vztah, ale sama o sobě neprokazuje příčinnou souvislost. Rozdíly hodin zařízení, zpoždění synchronizace a neúplné logy musí být uvedeny jako omezení.

## 6. Provenience, stav a nejistota

Každá hrana a každý odvozený vztah musí odkazovat na podkladové artefakty, pravidlo nebo analytický běh. Musí být možné zjistit, proč vztah vznikl, která data jej podporují, která data mu odporují a jaké předpoklady byly použity.

ADR-005 dosud nemá schválenou konečnou klasifikaci nejistých vztahů. Do jejího schválení tento dokument neurčuje finální stupnici ani automatické prahy. Uživatelské rozhraní musí přinejmenším odlišit ověřený fakt, analytický návrh a vyvrácený vztah; přesné stavy a jejich význam budou synchronizovány s ADR-005.

## 7. Analytické rozhraní

Grafový průzkumník má podporovat:
- filtrování podle typu uzlu a hrany, zdroje, období a případu;
- rozbalení přímých a vícestupňových sousedů;
- zobrazení provenience a důkazních podkladů;
- přechod mezi grafem, časovou osou a detailem záznamu;
- odlišení potvrzených záznamů, návrhů a vyvrácených vztahů;
- export pohledu s vysvětlením filtrů a omezení.

Rozmístění uzlů je pouze vizualizační pomůcka. Nesmí vytvářet dojem kauzality nebo důkazní síly.

## 8. Výkon a konzistence

Grafové dotazy musí být omezeny rozsahem případu, hloubkou průchodu a počtem vrácených uzlů. Výpočty musí být deterministické nebo musí zaznamenat náhodné či konfigurační parametry. Změna vstupních dat nebo pravidel musí umožnit identifikovat zastaralé odvozené vztahy a bezpečně vytvořit novou verzi výsledku.

## 9. Otevřená rozhodnutí

- konečná klasifikace nejistých vztahů v ADR-005;
- schéma uzlů, hran a jejich vlastností;
- indexace a strategie grafových dotazů v SQLite;
- deduplikace entit a řešení konfliktů;
- algoritmy časové korelace a jejich parametry;
- vizualizace, limity grafu a export analytických pohledů.

## 10. Stav

DRAFT 0.1. Dokument vychází ze schváleného směru grafové vrstvy v ADR-005, ale nepředjímá jeho dosud otevřené detaily ani konečnou klasifikaci nejistoty.


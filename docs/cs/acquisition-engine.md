# AGRAT – Akviziční engine
<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/acquisition-engine.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---


**Verze:** 0.1  
**Stav:** DRAFT – logický návrh  
**Požadavky:** R-001, R-002, R-003, R-006  
**Závislosti:** ADR-001, ADR-002, ADR-003

## 1. Účel

Akviziční engine koordinuje oprávněné získávání dat z podporovaných mobilních zařízení a schválených importních zdrojů. Jeho úkolem není obcházet ochrany zařízení, ale zjistit dostupné schopnosti, ověřit oprávnění a bezpečně předat získaná data do Evidence Management.

## 2. Základní pravidla

- Akvizice probíhá pouze v rámci aktivního případu a doloženého oprávnění.
- Každá metoda musí mít zdokumentovaný účel, požadovaná oprávnění, zdroj, limity a očekávaný výstup.
- Není dovoleno vyžadovat root, jailbreak, odemčení bootloaderu, custom firmware ani změnu chráněných systémových komponent.
- ADB / USB debugging a doprovodná aplikace jsou volitelné a nesmějí být předpokladem základní analýzy.
- Nedostupná schopnost se zaznamená jako nedostupná; nesmí se simulovat úspěšný výsledek.
- Engine nesmí spouštět exploit ani aktivní testování proti vyšetřovanému zařízení.

## 3. Logický průběh

```mermaid
flowchart TD
    REQUEST[Požadavek na akvizici] --> CASE[Ověření případu a scope]
    CASE --> AUTH[Kontrola oprávnění]
    AUTH --> CAP[Detekce zařízení a capabilities]
    CAP --> PLAN[Plán povolených metod]
    PLAN --> EXEC[Řízené provedení]
    EXEC --> RESULT{Výsledek}
    RESULT -->|data získána| INGEST[Předání Evidence Management]
    RESULT -->|částečný výsledek| PARTIAL[Označit omezení a rozsah]
    RESULT -->|zamítnuto / nedostupné| DENY[Zaznamenat důvod]
    INGEST --> AUDIT[Audit akvizice]
    PARTIAL --> AUDIT
    DENY --> AUDIT
```

## 4. Capability Detection

Před výběrem metody se zjišťují dostupné informace, například platforma, model, verze OS, build, bezpečnostní aktualizace, dostupná rozhraní, uživatelská oprávnění a schopnosti konkrétního adaptéru. Každá schopnost musí mít stav a zdroj zjištění.

Doporučené stavy: AVAILABLE, UNAVAILABLE, REQUIRES_PERMISSION, UNSUPPORTED a UNKNOWN. UNKNOWN se nesmí interpretovat jako AVAILABLE.

## 5. Adaptéry

| Adaptér | Technologie | Hranice |
|---|---|---|
| Android | Kotlin, pouze pro potřebná nativní API | standardní oprávněná Android API; bez rootu a změn chráněného systému |
| iOS | Swift, pouze pro potřebná nativní API | dostupná oficiální rozhraní a oprávněné exporty; bez jailbreaku |
| File / diagnostic import | Python | explicitní výběr zdroje, validace formátu a provenience |

Konkrétní podporované OS verze, protokoly a metody zůstávají otevřenými rozhodnutími.

## 6. Záznam akvizice

Každý běh musí zaznamenat minimálně ID případu, identifikaci zdroje, identifikaci adaptéru a jeho verzi, čas zahájení a ukončení, zvolenou metodu, oprávnění a jejich původ, výsledek, omezení, chybové stavy a odkazy na vzniklé důkazní záznamy.

Při částečném nebo přerušeném běhu musí být rozsah získaných dat explicitně označen. Akviziční metadata nesmějí obsahovat nepotřebné kopie citlivého obsahu.

## 7. Bezpečnostní kontroly

Policy Enforcement Core musí kontrolovat scope před každou citlivou operací, nikoli pouze při otevření případu. Změna zařízení, metody, oprávnění nebo cílového zdroje vyžaduje nové vyhodnocení. Pokud kontrolu nelze dokončit, operace se zastaví.

## 8. Otevřené otázky

- konkrétní seznam podporovaných zařízení a verzí OS;
- přesné akviziční kontrakty Android/iOS adaptérů;
- procesní izolace parserů a adaptérů;
- limity velikosti, timeouty, retry a obnova přerušených běhů;
- uživatelský a právní workflow pro doložení oprávnění.

## 9. Stav

DRAFT 0.1. Dokument definuje logické chování a bezpečnostní hranice, nikoli implementační API.


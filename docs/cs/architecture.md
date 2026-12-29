# AGRAT – Architektura systému
<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile: Android + iOS" src="https://img.shields.io/badge/Mobile-Android_%2B_iOS-3a7d44?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Rozsah produktu](product-scope.md) · [Komponenty](system-components.md) · [🇬🇧 English](../en/architecture.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Verze:** 0.1  
**Stav:** DRAFT – logický návrh  
**Rozsah:** desktopová aplikace Windows, mobilní adaptéry Android/iOS a lokální datová vrstva  
**Závazné podklady:** ADR-001 až ADR-004; ADR-005 zůstává PROPOSED

## 1. Účel a hranice

Tento dokument popisuje logickou architekturu a hranice komponent AGRAT. Neurčuje dosud neschválená interní API, fyzické databázové schéma, konkrétní IPC protokol, balení aplikace ani distribuční mechanismus. Tyto volby musí být řešeny samostatně v ADR.

Schválené technologické rozhodnutí: Python 3.13+ jako hlavní aplikační a analytické jádro, PySide6/Qt pro Windows GUI, Typer + Rich pro CLI, SQLite jako lokální datový kontejner, Pydantic pro validaci, Cryptography pro kryptografické operace a Kotlin/Swift pouze pro účelové mobilní adaptéry.

## 2. Architektonické principy

- **Local-first:** běžné pracovní postupy fungují bez cloudu a vzdáleného serveru.
- **Shared core:** GUI a CLI volají stejné aplikační služby; analytická logika se neduplikuje v prezentačních vrstvách.
- **Least privilege:** každá akviziční schopnost je povolena jen s nezbytnými oprávněními a doloženým rozsahem.
- **Evidence before inference:** originální důkazní obsah je oddělen od normalizovaných dat, analytických nálezů a hypotéz.
- **Provenance by design:** každá transformace a analytický vztah musí mít dohledatelný původ.
- **Capability-aware:** dostupnost funkcí se zjišťuje pro konkrétní zařízení, OS, verzi a oprávnění; nepředpokládá se univerzální přístup.
- **Fail closed:** pokud nelze ověřit autorizaci nebo bezpečnostní podmínku, chráněná operace se nespustí.

## 3. Kontext systému

```mermaid
flowchart TB
    Operator[Operátor / analytik] --> GUI[Windows GUI · PySide6]
    Operator --> CLI[CLI · Typer + Rich]
    GUI --> APP[Aplikační služby · Python]
    CLI --> APP
    APP --> POLICY[Policy Enforcement Core]
    APP --> ACQ[Acquisition Orchestrator]
    APP --> ANALYSIS[Analytical Services]
    APP --> EVIDENCE[Evidence Management]
    ACQ --> ANDROID[Android adapter · Kotlin]
    ACQ --> IOS[iOS adapter · Swift]
    ACQ --> IMPORT[Authorized file / diagnostic imports]
    ANALYSIS --> TI[Threat Intelligence]
    ANALYSIS --> CORR[Correlation & Timeline]
    APP --> DB[(SQLite · case container)]
    EVIDENCE --> DB
    ANALYSIS --> DB
    POLICY --> AUDIT[Audit records]
    AUDIT --> DB
```

Diagram představuje logické vztahy, nikoli schválený procesní protokol nebo konkrétní rozhraní.

## 4. Komponenty a odpovědnosti

| Komponenta | Odpovědnost | Nesmí |
|---|---|---|
| Presentation Layer | GUI, CLI, vizualizace, uživatelský vstup | obcházet aplikační služby nebo provádět vlastní akvizici |
| Application Core | případy, životní cyklus úloh, orchestrace, konfigurace | duplikovat analytiku v GUI/CLI |
| Policy Enforcement Core | autorizace, scope, capability checks, oddělení režimů | povolit operaci jen na základě UI přepínače |
| Acquisition Adapters | získat dostupná data přes povolená rozhraní | root, jailbreak, skryté sledování nebo neoprávněný přístup |
| Evidence Management | ingest, neměnnost originálu, pracovní kopie, chain of custody | přepsat originální důkaz analytickým výstupem |
| Artifact Analysis | parsování a normalizace artefaktů | vydávat odvozenou hodnotu za původní záznam |
| [Intelligence Engine](intelligence-engine.md) | lokální CTI/CVE data, pravidla a indikátory | automaticky útočit na cílové zařízení |
| [Correlation Engine](correlation-engine.md) | vztahy, časové osy, hypotézy a provenience | zaměnit korelaci za kauzalitu nebo identitu |
| Reporting | reprodukovatelné reporty a limity analýzy | skrýt neznámé nebo nepotvrzené výsledky |

## 5. Hlavní datový tok

```mermaid
sequenceDiagram
    actor Analyst as Analytik
    participant UI as GUI / CLI
    participant App as Application Core
    participant Policy as Policy Core
    participant Adapter as Acquisition Adapter
    participant Evidence as Evidence Manager
    participant Analysis as Analysis Services
    participant DB as SQLite
    Analyst->>UI: Založení případu a požadavek na akvizici
    UI->>App: Validovaný požadavek
    App->>Policy: Ověření oprávnění, scope a schopností
    Policy-->>App: Povolit / zamítnout + důvod
    App->>Adapter: Spustit pouze povolenou akvizici
    Adapter-->>Evidence: Získaná data + metadata provenience
    Evidence->>DB: Uložit originál a akviziční záznam
    Evidence-->>Analysis: Předat pracovní kopii / řízený vstup
    Analysis->>DB: Uložit nálezy a vazby na zdroje
    App-->>UI: Stav, omezení a výsledek
    UI-->>Analyst: Přezkoumatelný výstup
```

Každý krok musí být auditovatelný. Zamítnutá akvizice nesmí vytvořit záznam, který by vypadal jako úspěšně získaný důkaz.

## 6. Datové a důkazní hranice

ADR-004 schvaluje ukládání originálních důkazních souborů jako BLOB přímo v SQLite. Originál je po přijetí neměnný pro běžné analytické operace. Analýza používá samostatně evidovanou pracovní kopii s vazbou na původní důkaz a historii vytvoření.

ADR-005 zatím není schváleno jako celek. Zvolený směr počítá s hybridní reprezentací atributů událostí, interním integer ID + externím UUID a grafovou vrstvou nad SQLite. Konečné tabulky, indexy, JSON schémata a implementace grafu zůstávají otevřené.

## 7. Chybové a nejisté stavy

Komponenty musí rozlišovat alespoň: úspěch, částečný výsledek, zamítnuto politikou, nedostupná schopnost, nedostatečná oprávnění, chyba zdroje, chyba integrity a neznámý stav. Nedostupná data nesmí být převedena na prázdnou či bezpečnou hodnotu.

## 8. Otevřená rozhodnutí

- interní API aplikačních služeb a kontrakty modulů;
- procesní izolace a spouštění analytických modulů;
- IPC hranice mezi Python jádrem a nativními adaptéry;
- databázové schéma a migrace podle ADR-005;
- šifrování, správa klíčů, zálohování a obnova;
- distribuce, podepisování a aktualizace;
- konkrétní podporované verze Androidu a iOS.

## 9. Stav dokumentu

DRAFT 0.1. Tento dokument popisuje logickou architekturu a nesmí být považován za schválenou implementační specifikaci.

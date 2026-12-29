# AGRAT – Bezpečnostní model
<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile: Android + iOS" src="https://img.shields.io/badge/Mobile-Android_%2B_iOS-3a7d44?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Rozsah produktu](product-scope.md) · [Komponenty](system-components.md) · [🇬🇧 English](../en/security.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Verze:** 0.1  
**Stav:** DRAFT – bezpečnostní návrh  
**Normativní požadavky:** R-001 až R-006  
**Související rozhodnutí:** ADR-001, ADR-002, ADR-003, ADR-004, ADR-005

## 1. Bezpečnostní cíle

Bezpečnostní model musí chránit důkazní data, zabránit neoprávněné akvizici, oddělit běžné vyšetřovací operace od laboratorního výzkumu a zajistit auditovatelnost každé citlivé akce. Bezpečnost nesmí být závislá pouze na UI, dobré vůli operátora nebo názvu modulu.

## 2. Základní požadavky

| ID | Požadavek | Architektonické vynucení |
|---|---|---|
| R-001 | Zero-Root Forensics | běžná akvizice bez root, jailbreaku, odemčení bootloaderu či změny chráněných komponent |
| R-002 | Least Privilege Acquisition | minimální oprávnění, evidence metody a omezení přístupu |
| R-003 | Capability Detection | detekce schopností konkrétního modelu, OS, verze a konfigurace |
| R-004 | Automated Device Security Assessment | PASS / FAIL / UNKNOWN / NOT ACCESSIBLE; nedostupné není PASS |
| R-005 | Vulnerability Intelligence & Defensive Research | detekce, korelace a bezpečné laboratorní ověřování |
| R-006 | Controlled Vulnerability Research & Authorized Testing | aktivní testování jen v autorizované izolované laboratoři s vynuceným scope a auditem |

## 3. Hranice důvěry

```mermaid
flowchart TB
    USER[Operátor] --> UI[GUI / CLI · nedůvěryhodný vstup]
    UI --> APP[Application Core]
    APP --> AUTH[Authorization & Scope Gate]
    AUTH -->|povoleno| ACQ[Acquisition boundary]
    AUTH -->|zamítnuto| DENY[Zamítnutí + audit]
    ACQ --> DEVICE[Zařízení / importní zdroj]
    ACQ --> INGEST[Evidence ingestion]
    INGEST --> STORE[(SQLite case container)]
    STORE --> WORK[Oddělená pracovní kopie]
    WORK --> ANALYSIS[Analytické moduly]
    LAB[Izolovaná výzkumná laboratoř] --> LABGATE[Samostatná autorizace + scope]
    LABGATE --> LABRUN[Laboratorní běh]
    LABRUN --> AUDIT[Auditní evidence]
    ANALYSIS --> AUDIT
    DENY --> AUDIT
```

Uživatelský vstup, importované soubory, mobilní zařízení a analytické moduly jsou samostatné hranice důvěry. Data z těchto zdrojů se považují za nedůvěryhodná až do validace.

## 4. Vynucení autorizace

Každá citlivá operace musí před spuštěním projít centrální kontrolou, která ověří:

1. identitu a oprávnění operátora v rámci lokální aplikace;
2. aktivní případ a jeho zdokumentovaný rozsah;
3. právní titul nebo jiné doložené oprávnění k danému zdroji;
4. povolenou metodu akvizice a potřebná oprávnění;
5. schopnosti a omezení konkrétního zařízení;
6. zda operace patří do běžného forenzního režimu, nebo do samostatné výzkumné laboratoře.

Výsledek kontroly musí být explicitní. Neznámý nebo neověřitelný stav znamená zamítnutí chráněné operace. UI nesmí být jediným místem, kde se tato pravidla kontrolují.

## 5. Oddělení vyšetřování a výzkumu

Běžné vyšetřovací prostředí nesmí spouštět exploit PoC ani aktivní testování proti vyšetřovanému zařízení. Laboratorní prostředí musí mít vlastní autorizaci, explicitní seznam povolených cílů, časové nebo účelové omezení, izolaci běhu a audit vstupů, výstupů a artefaktů.

Přenos laboratorních výstupů do threat intelligence může proběhnout pouze jako kontrolovaný import dat. Nesmí přenášet možnost spouštět laboratorní operace do běžného případu.

## 6. Ochrana důkazů

- originální BLOB po ingestu nesmí být měněn běžnou analytickou cestou;
- pracovní kopie musí mít vazbu na originál, důvod vytvoření a historii transformací;
- každý ingest a export musí vytvořit auditní událost;
- neúspěšný nebo přerušený ingest musí být označen jako neúplný a nesmí být prezentován jako kompletní důkaz;
- kryptografická integrita musí být ověřitelná; konkrétní algoritmus a správa klíčů zůstávají otevřenými rozhodnutími;
- automatický upload důkazů mimo lokální stanici je zakázán.

## 7. Stav zařízení a interpretace

Automatické hodnocení používá stavy:

| Stav | Význam |
|---|---|
| PASS | kontrola proběhla a splnila definované kritérium |
| FAIL | kontrola proběhla a kritérium nebylo splněno |
| UNKNOWN | výsledek nelze spolehlivě určit |
| NOT ACCESSIBLE | potřebný údaj nebo rozhraní není dostupné |

PASS se vztahuje pouze na konkrétní kontrolu a její podmínky. Není potvrzením, že zařízení je zcela bezpečné. Nedostupná data nesmějí být interpretována jako bezpečný stav.

## 8. Audit a odpovědnost

Auditní záznamy mají zachytit alespoň aktéra, čas, případ, operaci, cílový zdroj, použitou metodu, výsledek autorizace, změny stavu a odkazy na vytvořené důkazní záznamy. Audit nesmí bezdůvodně kopírovat citlivý obsah důkazů.

## 9. Hrozby a mitigace

| Hrozba | Požadovaná mitigace |
|---|---|
| Neoprávněná akvizice | centrální Authorization & Scope Gate; fail-closed |
| Manipulace s důkazem | neměnný originál, pracovní kopie, integritní ověření, audit |
| Chybný nebo škodlivý artefakt | validace, bezpečné parsování, limity zdrojů, izolace parserů |
| Záměna korelace za fakt | oddělení nálezů a hypotéz, provenience, explicitní nejistota |
| Zneužití laboratorního modulu | oddělené prostředí, allowlist cílů, izolace a audit |
| Únik dat | lokální provoz, zákaz automatických uploadů, řízení přístupu k úložišti |

## 10. Otevřené bezpečnostní volby

Konkrétní model lokálních uživatelských rolí, šifrování databáze a záloh, správa klíčů, hashovací algoritmus, sandbox technologie, podepisování balíčků a reakce na kompromitaci pracovní stanice vyžadují samostatná technická rozhodnutí.

## 11. Stav dokumentu

DRAFT 0.1. Tento dokument převádí schválené bezpečnostní požadavky do logických kontrol. Nenahrazuje detailní threat model ani bezpečnostní testování implementace.

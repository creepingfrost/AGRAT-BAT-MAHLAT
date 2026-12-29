<div align="center">

# AGRAT – BAT MAHLAT

**Mobilní intelligence a digitální forenzní platforma**  
*Mobile Intelligence & Digital Forensics Platform*

<img src="docs/assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172">

<img alt="Project: Architecture phase" src="https://img.shields.io/badge/Project-Architecture_phase-172554?style=flat-square"> <img alt="Documentation: Bilingual CS + EN" src="https://img.shields.io/badge/Documentation-Bilingual_CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square"> <img alt="Deployment: Local-first" src="https://img.shields.io/badge/Deployment-Local-first-0e8a70?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="AI collaboration: ChatGPT" src="https://img.shields.io/badge/AI_collaboration-ChatGPT-10a37f?style=flat-square">

**Česká dokumentace** · [English documentation](README.en.md)

</div>

---

## Přehled

AGRAT je navrhovaná modulární platforma pro mobilní digitální forenziku, oprávněné získávání digitálních dat, bezpečnostní výzkum, threat intelligence a korelaci digitálních stop. Cílem je vytvářet dohledatelné, reprodukovatelné a technicky podložené analytické výstupy.

> [!IMPORTANT]
> AGRAT je v dokumentační a architektonické fázi. Uvedené technologie a rozhodnutí popisují schválený návrhový základ, nikoli hotovou nebo vydanou aplikaci. Implementační úspěchy, testovací výsledky ani bezpečnostní certifikace se neprezentují bez ověřitelných důkazů.

> [!TIP]
> **Princip AGRAT:** každý nález musí být dohledatelný ke zdroji, metodě získání a analytickému postupu. Neznámý nebo nedostupný údaj není potvrzením bezpečného stavu.


> **AI spolupráce:** Na návrhu, technické analýze a dokumentaci AGRAT autor spolupracuje s ChatGPT (OpenAI) jako AI asistentem. Odpovědnost za cíle projektu, schválení technických rozhodnutí a výslednou podobu zůstává na autorovi.

## Dokumentace

| Oblast | Čeština | English |
|---|---|---|
| Rozsah produktu | [Rozsah produktu](docs/cs/product-scope.md) | [Product scope](docs/en/product-scope.md) |
| Architektura | [Architektura](docs/cs/architecture.md) | [Architecture](docs/en/architecture.md) |
| Bezpečnostní model | [Bezpečnost](docs/cs/security.md) | [Security](docs/en/security.md) |
| Datový model | [Datový model](docs/cs/data-model.md) | [Data model](docs/en/data-model.md) |
| Testování a validace | [Testování](docs/cs/testing-validation.md) | [Testing & validation](docs/en/testing-validation.md) |
| Lokální provoz a nasazení | [Nasazení](docs/cs/deployment.md) | [Deployment](docs/en/deployment.md) |
| Intelligence Engine | [Intelligence Engine](docs/cs/intelligence-engine.md) | [Intelligence Engine](docs/en/intelligence-engine.md) |
| Correlation Engine | [Korelační engine](docs/cs/correlation-engine.md) | [Correlation Engine](docs/en/correlation-engine.md) |
| Akviziční engine | [Akvizice](docs/cs/acquisition-engine.md) | [Acquisition engine](docs/en/acquisition-engine.md) |
| Správa důkazů | [Správa důkazů](docs/cs/evidence-management.md) | [Evidence management](docs/en/evidence-management.md) |
| Systémové komponenty | [Systémové komponenty](docs/cs/system-components.md) | [System components](docs/en/system-components.md) |
| Aplikační služby a interní kontrakty | [Aplikační služby](docs/cs/application-services.md) | [Application services](docs/en/application-services.md) |
| Autorizace a izolace modulů | [Autorizace a izolace](docs/cs/authorization-and-isolation.md) | [Authorization & isolation](docs/en/authorization-and-isolation.md) |
| Integrita důkazů a kryptografie | [Integrita důkazů](docs/cs/evidence-integrity.md) | [Evidence integrity](docs/en/evidence-integrity.md) |
| Zálohování a obnova | [Zálohování](docs/cs/backup-recovery.md) | [Backup & recovery](docs/en/backup-recovery.md) |
| Mobilní adaptéry | [Platformní adaptéry](docs/cs/platform-adapters.md) | [Platform adapters](docs/en/platform-adapters.md) |
| Build a distribuce | [Release engineering](docs/cs/release-engineering.md) | [Release engineering](docs/en/release-engineering.md) |
| Implementační plán | [Roadmapa](docs/cs/implementation-roadmap.md) | [Implementation roadmap](docs/en/implementation-roadmap.md) |
| Architektonická rozhodnutí | [ADR index](docs/cs/decisions/) | [ADR index](docs/en/decisions/) |
| Otevřená technická rozhodnutí | [Registr rozhodnutí](docs/cs/decision-backlog.md) | [Open decision register](docs/en/decision-backlog.md) |

### Architektonická rozhodnutí

| ADR | Téma | Stav |
|---|---|---|
| [ADR-001](docs/cs/decisions/ADR-001-platform-strategy.md) | Cílové platformy | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-002](docs/cs/decisions/ADR-002-deployment-model.md) | Plně lokální provoz | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-003](docs/cs/decisions/ADR-003-technology-foundation.md) | Technologický základ | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-004](docs/cs/decisions/ADR-004-evidence-storage.md) | Ukládání důkazů v SQLite BLOB | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-005](docs/cs/decisions/ADR-005-data-model.md) | Datový model a graf vztahů | <img alt="Status: Proposed" src="https://img.shields.io/badge/Status-Proposed-8957e5?style=flat-square"> |

## Schválený technologický základ

| Vrstva | Technologie |
|---|---|
| Aplikační a analytické jádro | Python 3.13+ |
| Windows GUI | PySide6 / Qt |
| CLI | Typer + Rich |
| Lokální databáze a důkazní BLOB | SQLite |
| Validace dat | Pydantic |
| Kryptografické operace | Cryptography |
| Android adaptér | Kotlin |
| iOS adaptér | Swift |

Podrobnosti a hranice jednotlivých technologií jsou uvedeny v [ADR-003](docs/cs/decisions/ADR-003-technology-foundation.md).

## Zásady projektu

- **Lokální provoz:** běžné pracovní postupy nevyžadují cloud ani vzdálený server.
- **Oprávněná akvizice:** data se získávají pouze zákonnými a zdokumentovanými metodami.
- **Zero-root forenzika:** běžná analýza nevyžaduje root, jailbreak ani odemykání bootloaderu.
- **Integrita důkazů:** originální důkazní obsah je oddělen od pracovních kopií a analytických interpretací.
- **Provenience:** analytické vztahy a závěry musí mít dohledatelný původ.
- **Bezpečnostní hranice:** aktivní výzkum zranitelností je oddělen od akvizice a povolen pouze v autorizované laboratoři.
- **Nejistota se přiznává:** nedostupná data ani absence indikátoru nejsou důkazem, že ke kompromitaci nedošlo.

## Pravidla dokumentace

- Česká a anglická verze jsou obsahově i technicky rovnocenné.
- Technická rozhodnutí se nejprve projednávají a evidují v ADR.
- Stav `PROPOSED` není schválením; implementační specifikace vzniká až po příslušném rozhodnutí.
- Změna jedné jazykové verze vyžaduje kontrolu odpovídající verze druhé.
- Badge a stavové údaje vyjadřují skutečný stav repozitáře; nepoužívají se neověřená tvrzení.

## Aktuální fáze

**Dokumentace a architektura.** Implementace není předmětem této fáze. ADR-005 zůstává otevřené a jeho další části se schvalují postupně.

---

<div align="center">

**AGRAT – BAT MAHLAT** · H5N1 Research Identity

</div>

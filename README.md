<div align="center">

# AGRAT – BAT MAHLAT

### Mobilní intelligence · Digitální forenzika · Bezpečnostní výzkum

<p><em>Modulární, lokálně provozovaná platforma pro získávání, uchovávání, analýzu a korelaci digitálních stop.</em></p>

<img width="1254" height="1254" alt="Kybernetický emblém AGRAT s orbitou" src="https://github.com/user-attachments/assets/e423cce2-305c-483b-b2be-f06bebcf2652" />


<p>
<img alt="Project: Foundation build" src="https://img.shields.io/badge/Project-Foundation_build-172554?style=flat-square">
<img alt="Documentation: Bilingual CS + EN" src="https://img.shields.io/badge/Documentation-Bilingual_CS_%2B_EN-2563eb?style=flat-square">
<img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square">
<img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square">
<img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
<img alt="Deployment: Local-first" src="https://img.shields.io/badge/Deployment-Local--first-0e8a70?style=flat-square">
<img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square">
<img alt="AI collaboration: ChatGPT" src="https://img.shields.io/badge/AI_collaboration-ChatGPT-10a37f?style=flat-square">
</p>

**Česká dokumentace** · [English documentation](README.en.md)

</div>

---

> [!IMPORTANT]
> **Aktuální stav:** AGRAT je ve fázi FOUNDATION. Projekt postupně buduje lokálně provozovanou platformu pro mobilní inteligenci, digitální forenziku a bezpečnostní výzkum. Aktuální distribuce obsahuje instalovatelný Python balíček a základní příkazové rozhraní.

## Spuštění z GitHubu (Windows PowerShell)

### Požadavky

- Windows 10/11
- Git
- Python 3.13 nebo novější
- Python Launcher for Windows (`py`)

### Instalace a první spuštění

V PowerShellu spusť:

```powershell
git clone https://github.com/creepingfrost/AGRAT-BAT-MAHLAT.git
Set-Location AGRAT-BAT-MAHLAT

py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -e ".[dev]"

agrat --help
agrat status
agrat version
```

Pokud PowerShell blokuje aktivaci virtuálního prostředí, povol ji pouze pro aktuální relaci:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Spuštění bez aktivace virtuálního prostředí

Po instalaci lze CLI spustit přímo:

```powershell
.\.venv\Scripts\agrat.exe status
.\.venv\Scripts\python.exe -m agrat status
```

### Vývojářská instalace a testy

Volitelná skupina `dev` nainstaluje také Ruff, mypy a pytest. Testy lze spustit příkazem:

```powershell
pytest
```

Pro běžnou instalaci bez vývojářských nástrojů použij místo instalačního příkazu výše:

```powershell
python -m pip install -e .
```

### Co aktuálně spustíš

- `agrat --help` – přehled dostupných příkazů.
- `agrat status` – stav implementace a dostupných schopností.
- `agrat version` – verze balíčku.

Platforma se rozvíjí po navazujících etapách. Aktuální příkazy umožňují ověřit instalaci, verzi a stav aplikačního základu.

## O projektu

AGRAT je navrhovaná modulární platforma pro mobilní digitální forenziku, oprávněné získávání digitálních dat, bezpečnostní výzkum, threat intelligence a korelaci digitálních stop. Jejím cílem je vytvářet dohledatelné, reprodukovatelné a technicky podložené analytické výstupy.

<div align="center">

| **ZÍSKAT** | **UCHOVAT** | **PROPOJIT** | **VYSVĚTLIT** |
|:---:|:---:|:---:|:---:|
| Oprávněné zdroje a akvizice | Originální důkazy a provenience | Události, entity a vztahy | Časové osy a analytické závěry |

</div>

> **Základní princip:** každý nález musí být dohledatelný ke zdroji, metodě získání a analytickému postupu. Neznámý nebo nedostupný údaj není potvrzením bezpečného stavu.

## Architektura v kostce

```mermaid
flowchart LR
    A["Windows GUI<br/>PySide6"] --> C["Aplikační jádro<br/>Python"]
    B["CLI<br/>Typer + Rich"] --> C
    C --> D["Policy & Authorization"]
    C --> E["Acquisition"]
    C --> F["Intelligence"]
    C --> G["Correlation"]
    C --> H["Evidence Management"]
    E --> I["Android adapter<br/>Kotlin"]
    E --> J["iOS adapter<br/>Swift"]
    D --> K[("SQLite<br/>lokální případ")]
    F --> K
    G --> K
    H --> K
```

<p align="center"><sub>Logický přehled schváleného směru. Nejde o implementační diagram ani tvrzení, že jsou komponenty již hotové.</sub></p>

## Rychlá navigace

<table>
<tr>
<td width="50%" valign="top">

### 🧭 Začít návrhem
- [Rozsah produktu](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/product-scope.md)
- [Architektura systému](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/architecture.md)
- [Systémové komponenty](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/system-components.md)
- [Implementační plán](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/implementation-roadmap.md)

</td>
<td width="50%" valign="top">

### 🔬 Analytické jádro
- [Akviziční engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/acquisition-engine.md)
- [Intelligence Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/intelligence-engine.md)
- [Korelační engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/correlation-engine.md)
- [Datový model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/data-model.md)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🛡️ Důkazy a bezpečnost
- [Bezpečnostní model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/security.md)
- [Autorizace a izolace modulů](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/authorization-and-isolation.md)
- [Správa důkazů](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/evidence-management.md)
- [Integrita důkazů a kryptografie](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/evidence-integrity.md)

</td>
<td width="50%" valign="top">

### ⚙️ Provoz a kvalita
- [Aplikační služby](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/application-services.md)
- [Zálohování a obnova](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/backup-recovery.md)
- [Platformní adaptéry](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/platform-adapters.md)
- [Testování a validace](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/testing-validation.md)
- [Release engineering](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/release-engineering.md)

</td>
</tr>
</table>

## Schválený technologický základ

| Vrstva | Technologie |
|---|---|
| Aplikační a analytické jádro | **Python 3.13+** |
| Windows GUI | PySide6 / Qt |
| CLI | Typer + Rich |
| Lokální databáze a důkazní BLOB | SQLite |
| Validace dat | Pydantic |
| Kryptografické operace | Cryptography |
| Android adaptér | Kotlin |
| iOS adaptér | Swift |

Podrobnosti a hranice jednotlivých technologií jsou uvedeny v [ADR-003](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/ADR-003-technology-foundation.md).

## Zásady projektu

- **Lokální provoz:** běžné pracovní postupy nevyžadují cloud ani vzdálený server.
- **Oprávněná akvizice:** data se získávají pouze zákonnými a zdokumentovanými metodami.
- **Zero-root forenzika:** běžná analýza nevyžaduje root, jailbreak ani odemykání bootloaderu.
- **Integrita důkazů:** originální důkazní obsah je oddělen od pracovních kopií a analytických interpretací.
- **Provenience:** analytické vztahy a závěry musí mít dohledatelný původ.
- **Bezpečnostní hranice:** aktivní výzkum zranitelností je oddělen od akvizice a povolen pouze v autorizované laboratoři.
- **Nejistota se přiznává:** nedostupná data ani absence indikátoru nejsou důkazem, že ke kompromitaci nedošlo.

## Dokumentace

Česká a anglická dokumentace jsou obsahově i technicky rovnocenné. Kompletní katalog kapitol je dostupný níže.


| Oblast | Čeština | English |
|---|---|---|
| Rozsah produktu | [Rozsah produktu](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/product-scope.md) | [Product scope](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/product-scope.md) |
| Architektura | [Architektura](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/architecture.md) | [Architecture](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/architecture.md) |
| Bezpečnostní model | [Bezpečnost](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/security.md) | [Security](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/security.md) |
| Datový model | [Datový model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/data-model.md) | [Data model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/data-model.md) |
| Testování a validace | [Testování](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/testing-validation.md) | [Testing & validation](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/testing-validation.md) |
| Lokální provoz a nasazení | [Nasazení](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/deployment.md) | [Deployment](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/deployment.md) |
| Intelligence Engine | [Intelligence Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/intelligence-engine.md) | [Intelligence Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/intelligence-engine.md) |
| Correlation Engine | [Korelační engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/correlation-engine.md) | [Correlation Engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/correlation-engine.md) |
| Akviziční engine | [Akvizice](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/acquisition-engine.md) | [Acquisition engine](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/acquisition-engine.md) |
| Správa důkazů | [Správa důkazů](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/evidence-management.md) | [Evidence management](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/evidence-management.md) |
| Systémové komponenty | [Systémové komponenty](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/system-components.md) | [System components](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/system-components.md) |
| Aplikační služby a interní kontrakty | [Aplikační služby](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/application-services.md) | [Application services](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/application-services.md) |
| Autorizace a izolace modulů | [Autorizace a izolace](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/authorization-and-isolation.md) | [Authorization & isolation](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/authorization-and-isolation.md) |
| Integrita důkazů a kryptografie | [Integrita důkazů](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/evidence-integrity.md) | [Evidence integrity](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/evidence-integrity.md) |
| Zálohování a obnova | [Zálohování](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/backup-recovery.md) | [Backup & recovery](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/backup-recovery.md) |
| Mobilní adaptéry | [Platformní adaptéry](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/platform-adapters.md) | [Platform adapters](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/platform-adapters.md) |
| Build a distribuce | [Release engineering](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/release-engineering.md) | [Release engineering](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/release-engineering.md) |
| Implementační plán | [Roadmapa](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/implementation-roadmap.md) | [Implementation roadmap](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/implementation-roadmap.md) |
| Architektonická rozhodnutí | [ADR index](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/) | [ADR index](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decisions/) |
| Otevřená technická rozhodnutí | [Registr rozhodnutí](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decision-backlog.md) | [Open decision register](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/en/decision-backlog.md) |

### Architektonická rozhodnutí

| ADR | Téma | Stav |
|---|---|---|
| [ADR-001](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/ADR-001-platform-strategy.md) | Cílové platformy | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-002](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/ADR-002-deployment-model.md) | Plně lokální provoz | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-003](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/ADR-003-technology-foundation.md) | Technologický základ | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-004](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/ADR-004-evidence-storage.md) | Ukládání důkazů v SQLite BLOB | <img alt="Status: Approved" src="https://img.shields.io/badge/Status-Approved-2ea44f?style=flat-square"> |
| [ADR-005](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/ADR-005-data-model.md) | Datový model a graf vztahů | <img alt="Status: Proposed" src="https://img.shields.io/badge/Status-Proposed-8957e5?style=flat-square"> |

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

Podrobnosti a hranice jednotlivých technologií jsou uvedeny v [ADR-003](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/ADR-003-technology-foundation.md).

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

**Foundation.** Základní Python balíček a CLI jsou implementovány. Rozsáhlé funkce popsané v produktové vizi a ADR se budou dodávat postupně. ADR-005 zůstává otevřené a jeho další části se schvalují postupně.

---

<div align="center">

**AGRAT – BAT MAHLAT** · Civilian Mobile Intelligence & Digital Forensics

</div>

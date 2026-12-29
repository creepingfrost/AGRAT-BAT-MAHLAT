# ADR-002 – Provozní model: plně lokální

<p align="center"><img src="../../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Decision: Approved" src="https://img.shields.io/badge/Decision-Approved-2ea44f?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Domů projektu](../../../README.md) · [Rozsah produktu](../product-scope.md) · [Systémové komponenty](../system-components.md) · [🇬🇧 English](../../en/decisions/ADR-002-deployment-model.md)

**Architektonická rozhodnutí:** [ADR-001](ADR-001-platform-strategy.md) · [ADR-002](ADR-002-deployment-model.md) · [ADR-003](ADR-003-technology-foundation.md) · [ADR-004](ADR-004-evidence-storage.md) · [ADR-005](ADR-005-data-model.md)</p>

---

**Stav:** APPROVED  
**Datum rozhodnutí:** 2026-12-29  
**Rozsah:** provozní model, zpracování dat a umístění analytických komponent

## Kontext

AGRAT bude zpracovávat citlivá mobilní a forenzní data. Je proto nutné určit, zda bude jeho běžný provoz závislý na vzdálené infrastruktuře, serverech nebo cloudových službách.

## Zvažované varianty

- **A – Plně lokální:** aplikace, analytické komponenty, případy a důkazní data jsou provozovány a ukládány na pracovní stanici.
- **B – Hybridní:** lokální aplikace a data s volitelnými vzdálenými službami.
- **C – Serverový:** centrální server zajišťuje hlavní zpracování a ukládání, desktop funguje jako klient.

## Rozhodnutí

Vybrána varianta **A – Plně lokální provoz**.

AGRAT bude navržen jako samostatná Windows desktopová aplikace. Běžné vytváření případů, akvizice, analýza, korelace, správa důkazů a generování reportů nesmějí vyžadovat vzdálený server ani cloudovou službu.

### Závazné architektonické důsledky

- Aplikační a analytické komponenty běží lokálně na pracovní stanici.
- Případy a důkazní data jsou ukládány do lokálního úložiště pod kontrolou provozovatele.
- Základní pracovní postup musí být dostupný bez připojení k internetu.
- Automatické odesílání důkazů, telemetrie obsahující data případů nebo analytických výstupů na externí služby není povoleno.
- GUI a CLI používají lokální aplikační jádro.
- Bezpečnostní model musí počítat s fyzickým přístupem k pracovní stanici, oprávněními operačního systému, šifrováním úložiště a zálohováním.

## Co toto rozhodnutí samo o sobě neurčuje

Toto ADR neurčuje:
- konkrétní databázi ani formát lokálního úložiště;
- umístění datových adresářů;
- šifrovací algoritmy a správu klíčů;
- způsob zálohování a obnovy;
- zda bude možné ručně importovat aktualizační balíčky nebo threat-intelligence data získaná mimo AGRAT;
- zda některé budoucí funkce smějí volitelně komunikovat s externími zdroji.

Jakákoli volitelná síťová funkce musí být samostatně projednána, explicitně povolena a nesmí být podmínkou základního provozu. Automatické odesílání důkazních dat zůstává zakázáno.

## Důsledky

**Výhody**
- kontrola nad umístěním citlivých dat;
- žádná závislost na dostupnosti vzdálených služeb;
- možnost práce v izolovaném nebo offline prostředí;
- menší externí útočná plocha a jasnější hranice toku dat.

**Nevýhody a omezení**
- výpočetní a úložné nároky nese pracovní stanice;
- aktualizace a sdílení dat mezi analytiky vyžadují samostatně navržený proces;
- ztráta nebo porucha pracovní stanice může ohrozit dostupnost dat, pokud nebude správně řešeno zálohování;
- škálování na více uživatelů není součástí tohoto provozního modelu.

## Stav schválení

Uživatel schválil plně lokální provoz. Konkrétní úložiště, šifrování, zálohování a pravidla případné volitelné síťové komunikace zůstávají otevřenými rozhodnutími.

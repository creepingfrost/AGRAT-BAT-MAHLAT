# AGRAT – Lokální provoz a nasazení

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Deployment: Local" src="https://img.shields.io/badge/Deployment-Local-0e8a70?style=flat-square"> <img alt="Platform: Windows" src="https://img.shields.io/badge/Platform-Windows-0078d4?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [Evidence](evidence-management.md) · [🇬🇧 English](../en/deployment.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md)</p>

---

**Verze:** 0.1  
**Stav:** DRAFT – provozní návrh  
**Schválený model:** plně lokální Windows desktopová aplikace

## 1. Účel

Dokument popisuje provozní hranice AGRAT na pracovní stanici Windows. Nenahrazuje ADR-002 a nepředjímá dosud neschválené detaily instalace, šifrování, správy klíčů, zálohování nebo aktualizací.

## 2. Schválený provozní model

Podle ADR-002:
- GUI, CLI, aplikační služby a analytické moduly běží lokálně;
- případy, metadata a důkazní BLOB jsou uloženy v lokálním SQLite kontejneru;
- základní pracovní postup funguje bez internetu a vzdáleného serveru;
- automatické odesílání důkazů, dat případů nebo analytických výstupů na externí služby není povoleno;
- případný síťový import nebo aktualizace musí být samostatně projednány a explicitně povoleny.

## 3. Logické nasazení

```mermaid
flowchart TB
    USER[Operátor] --> GUI[Windows GUI · PySide6]
    USER --> CLI[CLI · Typer + Rich]
    GUI --> CORE[Lokální aplikační jádro · Python]
    CLI --> CORE
    CORE --> POLICY[Policy Enforcement]
    CORE --> MODULES[Analytické a akviziční moduly]
    CORE --> DB[(SQLite · případová databáze)]
    MODULES --> DB
    DB --> BACKUP[Řízená lokální záloha]
```

Schéma je logické. Neurčuje konkrétní adresářovou strukturu, instalační balíček, procesní topologii ani formát zálohy.

## 4. Hranice důvěry pracovní stanice

AGRAT předpokládá, že pracovní stanice je spravované prostředí pod kontrolou provozovatele. To samo o sobě nezaručuje její bezpečnost. Provozní návrh musí počítat s:
- přístupem k účtu Windows a oprávněními lokálních uživatelů;
- fyzickým přístupem k zařízení;
- škodlivým softwarem a kompromitací operačního systému;
- ztrátou, poškozením nebo odcizením pracovní stanice;
- neúplnými nebo neověřenými zálohami;
- nedůvěryhodnými importovanými soubory a aktualizačními balíčky.

AGRAT nesmí tvrdit, že lokální provoz automaticky znamená bezpečné úložiště.

## 5. Oddělení případů a laboratorního výzkumu

Vyšetřovací případy a laboratorní výzkum zranitelností musí být odděleny na úrovni oprávnění, datových kontextů, pracovních adresářů nebo databázových kontejnerů a auditních záznamů. Laboratorní nástroje nesmějí získat implicitní oprávnění k operacím proti zařízení evidovanému ve vyšetřovacím případu.

## 6. Aktualizace a import

Základní provoz nesmí záviset na automatické síťové aktualizaci. Aktualizační nebo CTI balíčky mohou být do budoucna importovány explicitním a auditovaným postupem, pokud budou samostatně schváleny jejich původ, integrita, kompatibilita a způsob návratu k předchozí verzi.

## 7. Zálohování a obnova

Zálohování je nezbytnou součástí provozního modelu, protože případová databáze obsahuje metadata i binární důkazní obsah. Záloha musí být konzistentní, chráněná a ověřitelně obnovitelná. Samotná existence kopie není důkazem úspěšné obnovitelnosti.

Konkrétní frekvence, umístění, retenční doba, šifrování, správa klíčů, ověření obnovy a postup při havárii zůstávají otevřenými rozhodnutími.

## 8. Otevřená rozhodnutí

Instalátor a distribuce, oprávnění a oddělení uživatelů Windows, datové adresáře, šifrování databáze, správa klíčů, zálohování a obnova, aktualizace, podepisování balíčků, diagnostické logy a bezpečná odinstalace.

## 9. Stav

DRAFT 0.1. Plně lokální provoz je schválen v ADR-002. Tento dokument popisuje logické provozní hranice; konkrétní nasazovací a obnovovací postupy zatím nejsou schváleny.


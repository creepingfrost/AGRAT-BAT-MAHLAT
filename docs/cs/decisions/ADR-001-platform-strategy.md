# ADR-001 – Strategie cílových platforem

<p align="center"><img src="../../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Decision: Approved" src="https://img.shields.io/badge/Decision-Approved-2ea44f?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Domů projektu](../../../README.md) · [Rozsah produktu](../product-scope.md) · [Systémové komponenty](../system-components.md) · [🇬🇧 English](../../en/decisions/ADR-001-platform-strategy.md)

**Architektonická rozhodnutí:** [ADR-001](ADR-001-platform-strategy.md) · [ADR-002](ADR-002-deployment-model.md) · [ADR-003](ADR-003-technology-foundation.md) · [ADR-004](ADR-004-evidence-storage.md) · [ADR-005](ADR-005-data-model.md)</p>

---

**Stav:** APPROVED  
**Datum rozhodnutí:** 2026-12-29  
**Rozsah:** cílové mobilní platformy a desktopové prostředí

## Kontext

AGRAT potřebuje určit, na jakých platformách bude pracovat a jaké prostředí bude používat analytik. Rozhodnutí ovlivňuje návrh aplikačního jádra, mobilních adaptérů, uživatelského rozhraní i budoucí distribuci.

## Zvažované varianty mobilní podpory

- **A – Android-first:** nejprve Android, iOS až v další etapě.
- **B – Android + iOS současně:** obě mobilní platformy jsou cílové od začátku návrhu.
- **C – Platform-independent Core first:** nejprve obecné jádro, mobilní adaptéry až následně.

## Rozhodnutí mobilní podpory

Vybrána varianta **B – Android + iOS současně**.

AGRAT bude od začátku navrhován s ohledem na obě platformy. Akviziční možnosti budou implementovány prostřednictvím oddělených adaptérů a nebudou považovány za ekvivalentní.

## Rozhodnutí desktopového prostředí

Uživatel zvolil **Windows desktopovou aplikaci s GUI a CLI**.

- GUI poskytne hlavní pracovní prostředí.
- CLI bude součástí produktu a poskytne automatizaci a skriptovatelné ovládání.
- Obě rozhraní budou používat společné aplikační a analytické jádro.
- Konkrétní UI framework, jazyk a způsob distribuce nebyly rozhodnuty tímto ADR. Jazyk a desktopový GUI framework byly následně schváleny v ADR-003; způsob distribuce zůstává otevřený.

## Důsledky

- Architektura musí oddělit společné aplikační služby od platformově specifických mobilních adaptérů.
- Je nutné počítat s rozdílnými bezpečnostními modely a omezeními Androidu a iOS.
- GUI a CLI nesmějí duplikovat analytickou logiku.
- Podpora platformy neznamená záruku dostupnosti všech dat.
- Technologický stack byl následně schválen v ADR-003. Pořadí implementace a distribuce zůstávají otevřenými rozhodnutími.

## Stav schválení

Rozhodnutí o cílových platformách a formě desktopové aplikace je schváleno. Implementační detaily zůstávají otevřené.

# ADR-001 – Strategie cílových platforem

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

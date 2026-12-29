# ADR-004 – Databázová vrstva a ukládání důkazních souborů

<p align="center"><img src="../../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Decision: Approved" src="https://img.shields.io/badge/Decision-Approved-2ea44f?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Domů projektu](../../../README.md) · [Rozsah produktu](../product-scope.md) · [Systémové komponenty](../system-components.md) · [🇬🇧 English](../../en/decisions/ADR-004-evidence-storage.md)

**Architektonická rozhodnutí:** [ADR-001](ADR-001-platform-strategy.md) · [ADR-002](ADR-002-deployment-model.md) · [ADR-003](ADR-003-technology-foundation.md) · [ADR-004](ADR-004-evidence-storage.md) · [ADR-005](ADR-005-data-model.md)</p>

---

**Stav:** APPROVED  
**Datum návrhu:** 2026-12-29  
**Rozsah:** vztah mezi lokální databází SQLite a úložištěm originálních důkazních souborů a pracovních kopií

## Kontext

ADR-002 schválilo plně lokální provoz AGRAT. ADR-003 schválilo SQLite jako lokální databázi pro případy, metadata, události a korelační vztahy. Tato rozhodnutí však neurčují, zda mají být samotné důkazní soubory ukládány do databáze, do běžné adresářové struktury, nebo do samostatného objektového úložiště na lokálním souborovém systému.

AGRAT musí zachovat oddělení originálních důkazních dat od pracovních kopií, dohledatelnost, integritu a chain of custody. Databáze a úložiště souborů musí být možné zálohovat a obnovovat jako konzistentní celek.

## Zvažované varianty

### A – SQLite + běžná adresářová struktura případů

- Metadata, události a odkazy jsou v SQLite.
- Originální důkazní soubory a pracovní kopie jsou uloženy jako běžné soubory v adresářích jednotlivých případů.
- Databáze uchovává relativní cestu, velikost, čas získání, původ a kontrolní hash každého souboru.

**Výhody**
- jednoduchá implementace a snadná ruční kontrola souborů;
- přirozená práce s velkými soubory;
- databáze zůstává relativně malá.

**Nevýhody**
- názvy a cesty souborů se mohou měnit;
- duplicitní soubory zabírají místo;
- je nutné důsledně hlídat přejmenování, přesuny a nekonzistenci mezi databází a souborovým systémem.

### B – SQLite + případově oddělené content-addressed úložiště

- SQLite uchovává metadata, provenienci, události, vztahy a odkazy na objekty.
- Originální důkazní soubory jsou uloženy jako objekty v odděleném lokálním úložišti konkrétního případu.
- Identifikátor objektu je odvozen z kryptografického hashe jeho obsahu; název původního souboru a další metadata jsou uloženy samostatně v databázi.
- Originální objekty se po přijetí považují za neměnné. Analýza probíhá nad oddělenými pracovními kopiemi.
- Deduplicace je omezena na jeden případ; mezi různými případy se objekty nesdílejí.

**Výhody**
- obsah objektu má stabilní identifikátor nezávislý na původním názvu nebo cestě;
- lze ověřovat integritu a detekovat duplicitní obsah v rámci jednoho případu;
- oddělení originálů a pracovních kopií je přehlednější;
- databáze zůstává menší a souborové úložiště zvládá velké binární objekty.

**Nevýhody**
- složitější proces bezpečného zápisu a obnovy po přerušení;
- nutnost řešit osiřelé objekty a databázové odkazy, které ukazují na chybějící soubory;
- objekty nejsou pro člověka přímo čitelné podle názvu;
- je nutné zajistit, aby běžné operace nemohly přepsat originální objekt.

### C – Ukládání důkazních souborů jako BLOB přímo v SQLite

- Metadata i binární obsah důkazních souborů jsou uloženy v databázi.
- Databáze představuje jediný hlavní datový kontejner případu.

**Výhody**
- databázové transakce mohou koordinovat metadata a binární obsah;
- jednodušší přenos jednoho databázového souboru;
- jednotný mechanismus zálohování databázového obsahu.

**Nevýhody**
- databáze může rychle narůstat do velmi velkých rozměrů;
- zálohování, obnova a údržba mohou být náročnější;
- práce s velkými binárními soubory může zhoršit provozní vlastnosti databáze;
- přímý přístup k originálním souborům mimo databázi je méně přirozený.

## Schválené rozhodnutí

Je schválena **varianta C – ukládání důkazních souborů jako BLOB přímo v SQLite**.

SQLite bude jediným primárním datovým kontejnerem případu pro strukturovaná metadata i binární obsah důkazních souborů. Záznamy o důkazech, jejich provenience, metadata, auditní události a binární obsah budou spravovány v rámci databázového modelu AGRAT. Konkrétní tabulky, vazby a schéma zůstávají předmětem samostatného návrhu.

Originální důkazní obsah musí být logicky a oprávněními oddělen od pracovních kopií. Originál se po přijetí nesmí běžnými analytickými operacemi měnit; analýza probíhá nad samostatně evidovanou pracovní kopií. Každá kopie musí zachovat vazbu na zdrojový důkaz a historii svého vytvoření.

**Důvody rozhodnutí**
- metadata a binární obsah mohou být zapsány a potvrzeny v rámci transakčního mechanismu SQLite;
- jeden databázový kontejner zjednodušuje přenos, správu a koordinaci záloh případu;
- odpadá samostatná synchronizace databázových odkazů s externím souborovým úložištěm;
- centralizované řízení přístupu k důkazům je jednodušší než kombinace databáze a volně přístupných souborů.

**Přijaté kompromisy a provozní důsledky**
- databáze může být velmi velká a její růst musí být sledován;
- zálohování, obnova, export a údržba musí být navrženy s ohledem na objem BLOB dat;
- práce s velkými objekty musí používat streamované nebo inkrementální čtení a zápis, aby se zbytečně nenačítaly celé soubory do paměti;
- transakční zápis musí atomicky koordinovat metadata a binární obsah; neúspěšná akvizice nesmí zanechat zdánlivě kompletní důkaz;
- provozní návrh musí vyhodnotit dopady zvoleného režimu SQLite, zejména WAL, checkpointing, limity souborového systému a souběžné čtení/zápis.

Toto rozhodnutí neurčuje konkrétní SQLite schéma ani implementační API pro BLOB. Tyto detaily budou navrženy a ověřeny samostatně.

## Otázky mimo rozsah tohoto ADR

Toto ADR samo o sobě neurčuje:
- konkrétní hashovací algoritmus a jeho případnou budoucí výměnu;
- šifrování úložiště, šifrování jednotlivých objektů ani správu klíčů;
- přesné adresáře a názvosloví;
- databázové schéma a migrační mechanismus;
- retenční pravidla, zálohování a obnovu;
- pravidla exportu a přenosu případu.

Tyto oblasti budou řešeny samostatně.

## Stav

**APPROVED** – varianta C byla výslovně vybrána uživatelem dne 2026-12-29. Varianty A a B nebyly zvoleny.

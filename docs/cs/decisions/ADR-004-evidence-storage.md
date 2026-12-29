# ADR-004 – Databázová vrstva a ukládání důkazních souborů

**Stav:** PROPOSED  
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

## Předběžné doporučení

Doporučenou variantou k projednání je **B – SQLite + případově oddělené content-addressed úložiště**.

Tato varianta nejlépe odpovídá požadavkům na oddělení originálních důkazů a pracovních kopií, kontrolu integrity a práci s velkými soubory. Zároveň omezení deduplikace na jeden případ snižuje riziko nechtěného odhalování vztahů mezi různými případy.

Implementace by musela bezpečně řešit zápis objektu a databázového záznamu jako koordinovaný proces. Návrh musí počítat s dočasným souborem, ověřením obsahu, atomickým dokončením zápisu, kontrolou konzistence a obnovou po pádu aplikace. Samotný souborový systém a SQLite nesdílejí jednu společnou transakci.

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

Návrh čeká na rozhodnutí uživatele. Žádná z variant A, B ani C zatím není schválena.

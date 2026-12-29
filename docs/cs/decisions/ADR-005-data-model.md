# ADR-005 – Databázové schéma a reprezentace událostí

<p align="center"><img src="../../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Decision: Proposed" src="https://img.shields.io/badge/Decision-Proposed-8957e5?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Domů projektu](../../../README.md) · [Rozsah produktu](../product-scope.md) · [Systémové komponenty](../system-components.md) · [🇬🇧 English](../../en/decisions/ADR-005-data-model.md)

**Architektonická rozhodnutí:** [ADR-001](ADR-001-platform-strategy.md) · [ADR-002](ADR-002-deployment-model.md) · [ADR-003](ADR-003-technology-foundation.md) · [ADR-004](ADR-004-evidence-storage.md) · [ADR-005](ADR-005-data-model.md)</p>

---

**Stav:** PROPOSED  
**Datum návrhu:** 2026-12-29  
**Rozsah:** logický datový model AGRAT, vztah relačních entit, událostí, důkazů a analytických korelací

## Kontext

ADR-003 schválilo SQLite jako lokální databázovou technologii. ADR-004 schválilo ukládání originálních důkazních souborů a pracovních kopií jako BLOB přímo v SQLite. Dosud však nebylo určeno, jak budou strukturována metadata případů, zařízení, akvizic, důkazů, událostí a analytických vztahů.

AGRAT musí podporovat různé zdroje a formáty dat, zachovat provenienci a integritu a umožnit reprodukovatelnou korelaci bez směšování původních artefaktů s analytickými interpretacemi.

## Zvažované varianty datového modelu

### A – Silně relační model

Doménové entity a jejich atributy jsou reprezentovány převážně pevnými relačními tabulkami a sloupci.

**Výhody**
- silná integrita pomocí primárních a cizích klíčů;
- přehledné vazby a validace;
- předvídatelné SQL dotazy a indexování.

**Nevýhody**
- přidávání nových typů artefaktů může vyžadovat časté změny schématu;
- velké množství specifických tabulek a vazeb;
- obtížnější reprezentace heterogenních a dosud neznámých atributů.

### B – Event-centric model

Události tvoří hlavní datovou strukturu. Ostatní informace jsou reprezentovány jako zdroje, kontext nebo vztahy k událostem.

**Výhody**
- přirozená podpora časových os a časové korelace;
- snadné rozšiřování o nové typy událostí;
- vhodný základ pro analýzu sekvencí a časových vztahů.

**Nevýhody**
- správa stabilních entit, jako jsou případy a zařízení, může být méně přehledná;
- složitější dotazování na aktuální stav entit;
- samotný event-centric přístup neposkytuje dostatečně pevný základ pro evidenci důkazů a jejich provenience.

### C – Hybridní relačně-událostní model

Relační část spravuje stabilní doménové entity a jejich integritu. Událostní část uchovává časové události a jejich vazby na zdroje a důkazy. Korelační část reprezentuje analytické vztahy a závěry odděleně od původních dat.

**Výhody**
- relační integrita pro případy, zařízení, zdroje, akvizice a důkazy;
- přirozená reprezentace událostí a časových os;
- flexibilita pro nové zdroje a typy artefaktů;
- jasné oddělení faktických dat, analytických nálezů a hypotéz.

**Nevýhody**
- složitější návrh a údržba;
- nutnost definovat jasné hranice mezi entitami, událostmi a analytickými objekty;
- vyžaduje promyšlené indexování a pravidla pro konzistenci.

## Předběžné doporučení

Relačně-událostní základ zůstává předmětem projednání. Uživatel navíc zvolil grafovou vrstvu vztahů nad SQLite jako směr pro mapování vztahů.

Předběžné logické oblasti:
- správa případů a jejich rozsahu;
- zařízení a jejich technické profily;
- zdroje dat a akviziční běhy;
- důkazy, BLOB obsah a pracovní kopie;
- události a jejich atributy;
- korelace a členství událostí v korelacích;
- analytické běhy a nálezy;
- auditní záznamy a reporty.

Toto členění je koncepční. Nepředstavuje schválený seznam tabulek ani konečné databázové schéma.

## Reprezentace atributů událostí – uživatelem zvolený směr

Pro události s různými strukturami atributů byl zvolen **hybridní způsob reprezentace**:

- společné a povinné vlastnosti události budou uloženy v relačních sloupcích;
- specifické atributy jednotlivých typů událostí budou uloženy v JSON dokumentu;
- atributy, které se stanou důležitými pro časté analytické dotazy, mohou být později materializovány do samostatných indexovaných sloupců nebo pomocných relačních struktur;
- struktura JSON atributů musí být validována podle verzovaného schématu konkrétního typu události;
- původní extrahované hodnoty a normalizované analytické hodnoty musí být rozlišitelné a dohledatelné ke zdroji.

Příklad společných relačních vlastností události:
- identifikátor události a případu;
- typ události;
- původní časová hodnota a časové pásmo;
- normalizovaný čas a přesnost;
- odkaz na zdroj a důkaz;
- stav validace a verze parseru.

JSON atributy mohou obsahovat například vlastnosti Bluetooth zařízení, GPS souřadnice, metadata hovoru nebo specifické systémové atributy. Tento příklad neurčuje konečné datové kontrakty.

Tento směr byl uživatelem vybrán při projednání ADR-005 dne 2026-12-29. **Neznamená však schválení celého hybridního databázového modelu ani konečného schématu.**

## Identifikace záznamů – uživatelem zvolený směr

Pro identifikaci databázových záznamů byl zvolen **hybridní model: interní číselné ID a externí UUID**.

- SQLite bude používat interní celočíselný primární klíč pro efektivní lokální vazby a indexování.
- Záznamy, které musí být jednoznačně odkazovatelné mimo konkrétní databázi, budou mít navíc UUID.
- Externí reference, exporty, importy a výměna dat mezi nástroji budou používat UUID, nikoli interní číselné ID.
- UUID musí být vytvořeno při vzniku záznamu a zůstat stabilní po celou dobu jeho životního cyklu.
- Databázové unikátní omezení musí zabránit duplicitě UUID.
- Import musí zachovat existující UUID a bezpečně řešit kolize; nesmí automaticky přepisovat již existující záznam.
- Interní ID se nesmí považovat za globálně unikátní identifikátor ani používat jako trvalá externí reference.

Tento přístup se má vztahovat na hlavní doménové a analytické záznamy, u nichž je potřeba stabilní externí identita. Konkrétní rozsah entit, UUID formát a pravidla importu/exportu budou upřesněny při návrhu schématu.

Uživatel zvolil tuto variantu dne 2026-12-29. Jde o schválený směr identifikace, nikoli o schválení celého databázového schématu nebo ADR-005 jako celku.

## Grafový model vztahů – uživatelem zvolený směr

Pro mapování vztahů mezi entitami, událostmi, důkazy a analytickými nálezy byla zvolena **varianta 3 – grafový model nad SQLite**.

Graf bude první třídou logickou vrstvou AGRAT, ale nebude vyžadovat samostatnou grafovou databázi. SQLite zůstává jediným primárním datovým kontejnerem podle ADR-002 a ADR-004. Relační entity a události zůstávají autoritativními záznamy; grafová vrstva nad nimi reprezentuje a zpřístupňuje vztahy.

### Logický princip

- **Uzly (nodes):** odkazují na existující entity a záznamy, například osoby, zařízení, účty, lokality, události, důkazy, zdroje, akvizice a analytické nálezy.
- **Hrany (edges):** vyjadřují typovaný vztah mezi dvěma uzly, například „pozorováno společně“, „odvozeno z“, „časově souvisí“, „používá zařízení“ nebo „je podloženo důkazem“.
- **Vlastnosti vztahu:** mohou nést časovou platnost, směr, zdroj, metodu odvození, míru jistoty, stav ověření a odkaz na důkazní podklad.
- **Provenience:** každá analyticky vytvořená hrana musí být dohledatelná k podkladovým artefaktům, pravidlu nebo analytickému běhu, který ji vytvořil.
- **Identita:** uzly odkazují na stabilní UUID příslušných záznamů; interní číselná ID zůstávají lokální implementační identifikátory.

Konkrétní fyzické tabulky a normalizace uzlů a hran zatím nejsou schváleny. Grafová vrstva nesmí vytvářet druhou, nekontrolovanou kopii důkazních dat ani nahrazovat relační integritu klíčových entit.

### Analytická a vizualizační vrstva

GUI má nabídnout interaktivní průzkumník vztahů inspirovaný způsobem mapování v aplikaci Obsidian:

- uzly a hrany budou vizuálně odlišeny podle typu;
- uživatel bude moci vybrat uzel a rozbalit jeho přímé nebo vícestupňové sousedy;
- graf bude možné filtrovat podle typu vztahu, zdroje, času, případu a stavu ověření;
- výběr uzlu zobrazí jeho původ, související důkazy a analytické vysvětlení;
- uživatel bude moci přecházet mezi grafem, časovou osou a detailem důkazu.

Graf je analytickou projekcí nad evidovanými daty, nikoli samostatným důkazem. Vizuální blízkost uzlů nesmí být interpretována jako důkaz příčinnosti, totožnosti, vlastnictví nebo fyzické přítomnosti. Hypotézy a nepotvrzené vztahy musí být odlišitelné od potvrzených faktických vazeb.

Tuto variantu uživatel zvolil dne 2026-12-29. Jde o zvolený architektonický směr; konkrétní databázové schéma, algoritmy průchodu grafem a technologie vizualizace zůstávají otevřené.

## Zásady, které musí konečný návrh zachovat

- Každá událost musí být dohledatelná ke konkrétnímu zdroji a důkaznímu artefaktu, pokud existuje.
- Původní časové údaje se nesmějí přepsat normalizovanými hodnotami.
- Neznámé nebo nedostupné atributy nesmějí být interpretovány jako nulové či nepravdivé hodnoty.
- Analytické korelace a hypotézy nesmějí měnit původní události.
- Verze parseru a schématu atributů musí být zaznamenána.
- Databázové vazby musí respektovat izolaci případů.
- JSON nesmí sloužit jako náhrada relačních vazeb pro klíčové entity.

## Otázky mimo rozsah tohoto návrhu

Tento návrh zatím neurčuje:
- konečný seznam tabulek, sloupců, primárních a cizích klíčů;
- konkrétní JSON schémata pro jednotlivé typy událostí;
- strategii indexování JSON atributů;
- normalizaci časových údajů a přesnou reprezentaci nejistoty;
- databázové migrace a kompatibilitu verzí parserů;
- pravidla retence, mazání a exportu;
- konkrétní SQLite pragmata, režim WAL a limity velikosti BLOB.

## Stav

**PROPOSED** – hybridní relačně-událostní model je doporučen k projednání. Uživatel zvolil hybridní reprezentaci atributů událostí, hybridní identifikaci interním ID a externím UUID a grafovou vrstvu vztahů nad SQLite. Celkový datový model a konečné schéma zatím nejsou schváleny.

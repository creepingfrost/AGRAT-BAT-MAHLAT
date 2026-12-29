# ADR-005 – Databázové schéma a reprezentace událostí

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

Doporučenou variantou k projednání je **C – hybridní relačně-událostní model**.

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

**PROPOSED** – hybridní relačně-událostní model je doporučen k projednání. Uživatel zvolil hybridní reprezentaci atributů událostí, ale celkový datový model a konečné schéma zatím nejsou schváleny.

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


## Víceúrovňové hodnocení nejistých vztahů – uživatelem zvolený směr

Uživatel zvolil **variantu 3 – víceúrovňové hodnocení vztahů**. Každá analyticky odvozená hrana musí mít explicitní stav hodnocení, odůvodnění a dohledatelnou provenienci. Hodnocení vyjadřuje sílu aktuální podpory konkrétního tvrzení, nikoli matematickou pravděpodobnost, právní závěr ani automatický důkaz skutečnosti.

### Úrovně hodnocení

1. **Potvrzený vztah (CONFIRMED)**
   - Dostupné podklady přímo a dostatečně podporují přesně vymezené tvrzení.
   - Původ, integrita, kontext a relevantní časové údaje podkladů byly přezkoumány.
   - Byly zváženy významné alternativní interpretace a známé rozpory.
   - Potvrzení musí být omezeno na rozsah toho, co podklady skutečně prokazují. Potvrzení společného výskytu například samo o sobě nepotvrzuje vlastnictví, identitu ani příčinnou souvislost.
   - Stav musí uvádět, kdo nebo jaký schválený analytický postup jej potvrdil a na základě kterých podkladů.

2. **Silně podložený vztah (STRONGLY_SUPPORTED)**
   - Více relevantních podkladů nebo jedna mimořádně přímá a ověřitelná stopa poskytuje silnou podporu tvrzení.
   - Podklady jsou konzistentní a jejich provenience je dostatečně známá.
   - Zůstává však významné omezení, neověřený předpoklad nebo alternativní vysvětlení, které brání označení CONFIRMED.
   - Musí být přesně popsáno, co ještě chybí k potvrzení.

3. **Pravděpodobný vztah (PROBABLE)**
   - Dostupné podklady podporují tvrzení více než konkurenční vysvětlení, ale podpora není rozhodující.
   - Existují mezery v pokrytí, nejistota v atribuci, časovém zařazení nebo nezávislosti zdrojů.
   - Závěr musí být prezentován jako pracovní analytická interpretace, nikoli jako zjištěný fakt.
   - Musí být uvedeny nejdůležitější alternativní hypotézy a způsob, jak by je bylo možné ověřit.

4. **Slabý vztah (WEAK)**
   - Existuje pouze omezená, nepřímá, neúplná nebo nejednoznačná indicie.
   - Podklad může sloužit k vytvoření vyšetřovací otázky nebo k návrhu dalšího ověření, ale sám o sobě nestačí k pevnému závěru.
   - Slabý vztah nesmí být v reportu formulován jako fakt ani použit jako jediný podklad pro závažné tvrzení.
   - Musí být zřejmé, proč byl vztah vůbec navržen a jaké informace chybí.

5. **Vyvrácený vztah (REFUTED)**
   - Dostupné ověřitelné podklady jsou v rozporu s přesně formulovaným tvrzením nebo jej vyvracejí v určeném rozsahu a čase.
   - Záznam se nemaže. Zůstává zachován včetně původního odůvodnění, vyvracejících podkladů, autora či analytického běhu a času změny.
   - Vyvrácení jednoho časového úseku nebo jedné interpretace automaticky nevyvrací širší či odlišně formulovaný vztah.
   - Pokud pozdější podklady změní závěr, vznikne nová verzovaná revize; historie předchozího vyvrácení zůstane dohledatelná.

### Co musí hodnocení obsahovat

Každý vztah musí nést alespoň:
- jednoznačně formulované tvrzení a typ vztahu;
- identifikátory obou koncových uzlů a směr vztahu, pokud je významově důležitý;
- aktuální úroveň hodnocení a stav přezkumu;
- vysvětlení, proč byla úroveň přidělena, včetně rozsahu a omezení tvrzení;
- odkazy na podpůrné i rozporné důkazní artefakty, události a zdroje;
- provenienci každého podkladu a informaci, zda jde o původní pozorování, extrahovanou hodnotu nebo analyticky odvozený údaj;
- použitou metodu, pravidlo, verzi parseru či analytického modulu a identifikátor analytického běhu;
- čas vytvoření a posledního přezkumu, autora nebo odpovědný proces;
- známé alternativní hypotézy, nevyřešené rozpory a doporučené další ověření.

Samotná číselná hodnota confidence není dostačující. Pokud bude později zavedeno numerické skóre, musí mít samostatně dokumentovanou metodiku, kalibraci, limity a verzi. Nesmí automaticky nahrazovat lidské přezkoumání ani být prezentováno jako statistická pravděpodobnost bez validovaného modelu.

### Oddělení různých druhů jistoty

AGRAT nesmí sloučit do jednoho skóre následující odlišné otázky:
- **Síla podpory tvrzení:** jak dobře podklady podporují konkrétní vztah.
- **Kvalita a integrita podkladu:** zda je artefakt čitelný, úplný, autentický a správně získaný.
- **Nezávislost zdrojů:** zda více zdrojů skutečně představuje nezávislá pozorování, nebo kopie téhož původního údaje.
- **Časová jistota:** jak přesně lze určit čas platnosti vztahu a jaká je časová odchylka.
- **Atribuční jistota:** zda lze zdroj, účet, zařízení nebo osobu přiřadit ke konkrétnímu subjektu.
- **Stav lidského přezkumu:** zda výsledek čeká na přezkum, byl přezkoumán, nebo byl zpochybněn.

Vysoká integrita artefaktu automaticky neznamená, že jeho interpretace je správná. Více záznamů odvozených z jednoho zdroje nesmí být započítáno jako více nezávislých potvrzení.

### Pravidla pro rozpory a alternativní vysvětlení

- Podpůrné i rozporné podklady musí být zachovány a zobrazeny; systém nesmí vybírat pouze informace podporující aktuální hypotézu.
- Rozpor nesmí být automaticky vyřešen podle počtu záznamů, skóre modulu nebo pořadí jejich importu.
- Analytik musí zaznamenat, zda rozpor vzniká odlišným časovým rozsahem, identitou, kvalitou zdroje, duplicitou, chybou parseru nebo neznámou příčinou.
- Pokud nelze rozpor vysvětlit, úroveň hodnocení musí zůstat odpovídajícím způsobem snížena nebo označena jako nevyřešená.
- Systém musí umožnit vytvořit konkurenční hypotézy nad stejnými podklady bez změny původních důkazů.


### Vícezdrojová podpora a rozporné důkazy

Jeden analytický vztah může být podpořen libovolným počtem evidovaných podkladů a současně může mít přiřazené podklady, které mu odporují. Podpůrné a rozporné podklady jsou samostatné, explicitně typované vazby k analytickému tvrzení; nesmějí být sloučeny do jediného seznamu bez rozlišení jejich role.

#### Role podkladů

Každá vazba mezi tvrzením a podkladem musí určit jeho roli alespoň jako:
- **Podpůrný (SUPPORTING):** podklad podporuje celé tvrzení nebo jeho přesně vymezenou část.
- **Rozporný (CONTRADICTING):** podklad je v rozporu s tvrzením nebo s jeho konkrétní částí.
- **Kontextový (CONTEXTUAL):** podklad pomáhá interpretovat tvrzení, ale sám jej přímo nepotvrzuje ani nevyvrací.
- **Neutrální / nerozhodný (INCONCLUSIVE):** podklad byl přezkoumán, ale jeho dopad na tvrzení není rozhodující nebo jej nelze určit.

Role se vztahuje k určitému tvrzení a jeho rozsahu, nikoli k důkazu obecně. Tentýž artefakt může podporovat jednu hypotézu, odporovat jiné a být pouze kontextový pro třetí. Analytik musí zaznamenat, kterou konkrétní část tvrzení podklad ovlivňuje.

#### Samostatná evidence každého podkladu

Každá vazba podkladu na tvrzení musí uchovávat:
- UUID tvrzení a UUID podkladu;
- roli podkladu a přesný popis toho, co podporuje nebo zpochybňuje;
- odkaz na konkrétní část artefaktu, událost, rozsah bajtů, záznam nebo časový úsek, pokud je dostupný;
- původní zdroj, akvizici a provenienci;
- vztah k jiným podkladům, včetně informace o možné duplicitě nebo společném původu;
- analytické zdůvodnění relevance a omezení interpretace;
- autora nebo analytický běh, čas přidání a historii změn;
- stav přezkumu a případné námitky.

Připojení podkladu nesmí měnit původní důkazní BLOB ani jeho metadata o integritě. Vazba je analytický záznam a musí být verzovatelná a auditovatelná.

#### Nezávislost a závislost zdrojů

AGRAT musí rozlišovat počet podkladů od počtu nezávislých zdrojů. Pokud několik záznamů pochází z jedné databáze, synchronizované kopie, stejného zařízení, stejného logovacího procesu nebo jednoho původního pozorování, nesmějí být automaticky považovány za nezávislé potvrzení.

Systém má umožnit zaznamenat:
- známý společný původ nebo odvození jednoho podkladu z jiného;
- pravděpodobnou závislost, pokud ji nelze plně ověřit;
- nezávislý původ, pokud je doložen;
- neznámou nezávislost, pokud dostupná data nestačí.

Neznámá nezávislost nesmí být interpretována jako nezávislost potvrzená. AGRAT nesmí mechanicky sčítat podpůrné podklady ani počítat jejich množství jako automatické skóre důvěryhodnosti.

#### Vyhodnocení konfliktu

Pokud existují podpůrné i rozporné podklady, systém musí:
- zachovat všechny podklady a jejich role;
- zobrazit, které konkrétní části tvrzení každý podklad podporuje nebo zpochybňuje;
- upozornit na nevyřešený rozpor a zabránit tomu, aby byl skryt souhrnným skóre;
- umožnit analytikovi zaznamenat vysvětlení konfliktu, například rozdílné časové období, odlišný identifikátor, duplicitu, chybu parseru nebo rozdílný kontext;
- zachovat alternativní hypotézy a umožnit jejich porovnání nad stejnými zdroji;
- vyžadovat odůvodnění při změně úrovně hodnocení, pokud se významně změní podpůrné nebo rozporné podklady.

Přítomnost jediného rozporného podkladu automaticky neznamená stav REFUTED. Stejně tak velký počet podpůrných podkladů automaticky neznamená CONFIRMED. Rozhodující je jejich relevance, kvalita, nezávislost, rozsah, provenience a vysvětlení rozporů.

#### Zobrazení a export

Detail vztahu musí poskytovat oddělené pohledy na podpůrné, rozporné, kontextové a nerozhodné podklady. U každého musí být možné otevřít původní evidovaný artefakt nebo jeho bezpečně zpřístupněnou část a zobrazit vazbu na akvizici a provenienci.

Graf může shrnout existenci podpůrných a rozporných podkladů, ale nesmí jejich obsah ani konflikt skrýt. Export a report musí zachovat role podkladů, jejich odkazy, odůvodnění, známé závislosti a nevyřešené rozpory. Souhrn nesmí nahradit přístup k jednotlivým podkladům.

### Životní cyklus a audit

- Nově vytvořený analytický vztah začíná jako neověřený kandidát; nesmí být implicitně považován za potvrzený.
- Každá změna úrovně, formulace tvrzení, podkladů nebo odůvodnění vytvoří auditovatelnou revizi.
- Předchozí revize se nepřepisují ani nemažou.
- Automatické moduly mohou navrhovat úroveň a vysvětlení, ale jejich výstup musí být označen jako strojově navržený.
- Přechod do CONFIRMED musí vyžadovat explicitní schválený přezkum. Automatický výpočet jej nesmí sám provést.
- Vyvrácené vztahy zůstávají dostupné pro audit a nesmějí být znovu aktivovány bez nové revize a nových podkladů.
- Změna analytického pravidla nebo parseru nesmí potichu přepsat starší výsledek; nový běh vytvoří nový výstup s vazbou na původní.

### Zobrazení v grafu a reportech

- Graf musí úrovně rozlišovat nejen barvou, ale také textovým štítkem nebo jiným přístupným vizuálním označením.
- Filtry musí umožnit zobrazit nebo skrýt jednotlivé úrovně a nevyřešené rozpory.
- Výběr hrany musí zpřístupnit tvrzení, odůvodnění, podklady, rozpory, provenienci, časovou platnost a historii revizí.
- Vyvrácené vztahy musí být ve výchozím pohledu vizuálně utlumené, nikoli odstraněné z evidence.
- Export a report musí zachovat slovní úroveň, její význam a omezení; samotná barva nebo grafická pozice nestačí.
- Vizuální blízkost, počet sousedních uzlů ani délka grafové cesty nesmí samy zvyšovat úroveň hodnocení.

### Omezení interpretace

Úrovně jsou analytickým nástrojem pro transparentní vyjádření míry podpory. Nejsou právními kategoriemi, automatickým určením viny, identifikace nebo vlastnictví a nepředstavují univerzálně kalibrované pravděpodobnosti. Každé tvrzení musí být hodnoceno v konkrétním kontextu, rozsahu, čase a s ohledem na limity dostupných dat.

Uživatel zvolil tuto variantu dne 2026-12-29. Tato volba schvaluje víceúrovňový přístup a výše uvedené zásady hodnocení jako návrhový směr. **Neschvaluje tím automaticky celé ADR-005, fyzické databázové schéma, konkrétní algoritmus skórování ani automatizované rozhodování.**

## Barevná sémantika analytických výstupů – uživatelem schválený směr

AGRAT bude používat jednotný, sémanticky konzistentní barevný systém pro rychlejší orientaci v grafu vztahů, časové ose, seznamech nálezů, detailech důkazů, CLI a exportovaných reportech. Barva je doplňkový vizuální signál; nikdy nenahrazuje textový stav, vysvětlení ani provenienci.

### Úrovně hodnocení vztahů

| Úroveň | Výchozí barva | Význam |
|---|---|---|
| `CONFIRMED` | Zelená `#16845B` | Potvrzený vztah v přesně vymezeném rozsahu |
| `STRONGLY_SUPPORTED` | Modrá `#2878C8` | Silně podložený vztah |
| `PROBABLE` | Oranžová `#D99A20` | Pravděpodobný, stále pracovní závěr |
| `WEAK` | Neutrální šedá `#788493` | Slabá nebo omezená podpora |
| `REFUTED` | Červená `#C44848` | Vyvrácené tvrzení v určeném rozsahu |

Jde o výchozí sémantické barvy, nikoli o neměnné barvy konkrétního widgetu. GUI musí zvolené barvy převést na vhodné popředí, pozadí, okraje a stavy pro světlý i tmavý motiv. Kontrast textu a důležitých grafických prvků musí být ověřen proti příslušným požadavkům přístupnosti před implementačním uzavřením design systému.

### Role důkazních podkladů

Role podkladu vůči konkrétnímu tvrzení je samostatná dimenze a nesmí být zaměněna za úroveň hodnocení vztahu:

| Role | Vizuální vodítko |
|---|---|
| `SUPPORTING` | Zelený symbol `+` a textový štítek |
| `CONTRADICTING` | Červený symbol `−` a textový štítek |
| `CONTEXTUAL` | Modrý symbol `i` a textový štítek |
| `INCONCLUSIVE` | Neutrální symbol `?` a textový štítek |

Barva role podkladu nesmí přepsat barvu ani význam úrovně vztahu. Například vztah `PROBABLE` může současně obsahovat podpůrné i rozporné podklady. Rozpor musí zůstat viditelný a nesmí být skryt souhrnným skóre.

### Pravidla použití a přístupnosti

- Barva nikdy nesmí být jediným prostředkem kódování. Každý stav musí mít také čitelný textový štítek a podle kontextu symbol, tvar, vzor nebo jiný nebarevný rozdíl.
- Legenda musí být dostupná v grafu, časové ose, seznamech, detailech a reportech, kde se barevné rozlišení používá.
- Barevné rozlišení musí zůstat srozumitelné při tisku v odstínech šedi a při běžných typech poruch barevného vidění.
- Neznámé, nedostupné nebo nevyhodnocené údaje musí používat neutrální prezentaci a explicitní textový stav; nesmějí být vizuálně zaměněny za `WEAK`, `REFUTED` ani bezpečný výsledek.
- Konflikt mezi podklady musí být možné rozpoznat i bez barev, například samostatným indikátorem konfliktu a počtem/typem podkladů.
- V CLI se barvy použijí pouze tam, kde je podporuje terminál. Výstup musí respektovat režim bez barev, například `NO_COLOR`, přesměrování do souboru a neinteraktivní běh.
- Exporty musí zachovat textové hodnoty a legendu; barva nesmí být jedinou informací přenesenou do PDF nebo jiného formátu.
- Barvy nesmějí vyjadřovat právní závěr, míru viny ani automatickou jistotu nad rámec definované úrovně podpory tvrzení.

Tento vizuální směr uživatel schválil dne 2026-12-29. Schválení se vztahuje na sémantické rozlišení a uvedenou výchozí paletu; neznamená schválení kompletního design systému, finálních kontrastních tokenů, konkrétního GUI widgetu ani implementace.

## Historie analytických závěrů a snapshoty podkladů – uživatelem zvolený směr

Pro zachování vývoje analytického názoru byla zvolena kombinace **neměnných revizí závěrů a samostatných snapshotů důkazních podkladů**.

Revize závěru a snapshot podkladů jsou dvě související, ale odlišné části záznamu:

- **Revize závěru** zachycuje přesné znění tvrzení, úroveň hodnocení, odůvodnění, autora nebo analytický běh a čas vytvoření.
- **Snapshot podkladů** zachycuje přesnou množinu podkladů a jejich analytických vazeb, ze kterých daná revize vycházela.

### Pravidla revizí

- Každá změna znění tvrzení, úrovně hodnocení, odůvodnění nebo množiny podkladů, která ovlivňuje závěr, vytvoří novou revizi.
- Již vytvořená revize se nepřepisuje ani nemaže. Nová revize na ni navazuje a zachovává historii předchozího hodnocení.
- Revize musí zaznamenat autora nebo identifikovatelný analytický proces, čas vytvoření, důvod změny a použitou verzi analytické metody.
- Automaticky vytvořená revize musí být označena jako výstup konkrétního analytického běhu. Automatický běh nesmí sám provést přechod do stavu CONFIRMED.
- Aktuální zobrazení závěru je odvozeno z poslední platné revize; nesmí nahrazovat ani skrývat starší revize.

### Obsah snapshotu podkladů

Snapshot musí umožnit zjistit, jaké informace měl analytik k dispozici při vytvoření konkrétní revize. Musí proto zachovat alespoň:

- identifikátor revize závěru a identifikátor snapshotu;
- odkazy na konkrétní důkazní artefakty, události a zdroje;
- roli každého podkladu (SUPPORTING, CONTRADICTING, CONTEXTUAL, INCONCLUSIVE);
- přesný rozsah podkladu, například odkaz na záznam, část artefaktu, rozsah bajtů nebo časový úsek, pokud je dostupný;
- tehdy známou provenienci, vazbu na akvizici a dostupné informace o původu či závislosti zdrojů;
- odůvodnění relevance podkladu a jeho omezení;
- verze parserů, schémat a analytických metod, které se na daném podkladu podílely, pokud jsou relevantní;
- čas vytvoření snapshotu a informaci, zda byly některé podklady nedostupné, neúplné nebo nevyhodnocené.

Snapshot zachycuje stav analytických vazeb v okamžiku vytvoření revize. Pozdější přidání, odebrání nebo změna role podkladu nesmí zpětně změnit starší snapshot; musí se projevit v nové revizi a novém snapshotu.

### Vztah k originálním důkazům

- Snapshot neukládá druhou kopii důkazního BLOB. Odkazuje na již evidovaný originální důkaz a jeho stabilní identifikátor.
- Odkazy musí umožnit dohledat konkrétní důkaz a jeho provenienci. Pokud má podklad vlastní verzované analytické metadata nebo extrakci, snapshot musí odkazovat na příslušnou konkrétní verzi, nikoli pouze na proměnlivý aktuální stav.
- Pozdější analytické zpracování, nové parsování nebo změna metadat nesmí změnit obsah již vytvořeného snapshotu.
- Snapshot není samostatným důkazem ani potvrzením správnosti interpretace. Dokládá, které podklady a jejich tehdy evidované vazby byly použity pro konkrétní analytický závěr.
- Způsob retence a případného odstranění důkazních dat musí být vyřešen samostatně. Odstranění nebo nedostupnost odkazovaného důkazu nesmí být prezentována tak, jako by snapshot stále umožňoval jeho přezkoumání.

### Příklad životního cyklu

1. První revize vyhodnotí vztah jako PROBABLE a vytvoří snapshot tehdy dostupných podpůrných i rozporných podkladů.
2. Později je přidán nový rozporný důkaz. Původní snapshot zůstane beze změny.
3. Analytik vytvoří novou revizi s hodnocením WEAK a novým snapshotem, který zahrnuje nový podklad.
4. Po dalším ověření vznikne další revize s novým hodnocením a vlastním snapshotem.

Tím lze rekonstruovat nejen současný závěr, ale také to, z jaké množiny podkladů a na základě jakého odůvodnění vycházela každá předchozí revize.

Tento směr uživatel zvolil dne 2026-12-29. Volba schvaluje princip neměnných revizí a samostatných snapshotů podkladů; **neschvaluje konkrétní fyzické tabulky, databázové schéma, algoritmus verzování ani pravidla retence a mazání důkazů.**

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

**PROPOSED** – hybridní relačně-událostní model je doporučen k projednání. Uživatel zvolil hybridní reprezentaci atributů událostí, hybridní identifikaci interním ID a externím UUID, grafovou vrstvu vztahů nad SQLite a neměnné revize se samostatnými snapshoty podkladů. Celkový datový model a konečné schéma zatím nejsou schváleny.

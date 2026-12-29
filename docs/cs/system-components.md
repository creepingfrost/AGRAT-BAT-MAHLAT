# AGRAT – Systémové komponenty

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Domů projektu](../../README.md) · [Rozsah produktu](product-scope.md) · [Systémové komponenty](system-components.md) · [🇬🇧 English](../en/system-components.md)

**Architektonická rozhodnutí:** [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Verze:** 0.6  
**Stav:** DRAFT – logický návrh s technologickým základem schváleným v ADR-003  
**Navazuje na:** Product Scope 0.2, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005

## 1. Účel

Dokument popisuje logické komponenty AGRAT, jejich odpovědnosti, hranice a vztahy. Schválený technologický základ je definován v ADR-003. Konkrétní interní API, databázové schéma, protokoly a implementační detaily zůstávají předmětem navazujících rozhodnutí.

## 2. Cílová prostředí

### 2.1 Windows Desktop Application

AGRAT bude plně lokální desktopová aplikace pro Windows se dvěma rozhraními:

- **GUI:** PySide6 / Qt – správa případů, konfigurace pracovních postupů, vizualizace nálezů, časové osy, evidence a reporty.
- **CLI:** Typer + Rich – automatizace, dávkové operace, skriptování, exporty a reprodukovatelné úlohy.

Obě rozhraní budou používat společné aplikační služby a analytické jádro implementované primárně v Pythonu. GUI ani CLI nesmějí obsahovat samostatnou kopii analytické logiky.

### 2.2 Mobilní adaptéry

Android a iOS budou obsluhovány samostatnými platformními adaptéry:

- **Android:** Kotlin.
- **iOS:** Swift.

Nativní jazyk se použije pouze tam, kde potřebná API, oprávnění nebo systémové schopnosti nejsou dostupné z Pythonu. Adaptér zprostředkuje pouze schopnosti, které jsou na konkrétním zařízení a verzi systému dostupné a oprávněné.

Systém nesmí předpokládat stejné možnosti na všech zařízeních. Mobilní adaptéry nesmějí přebírat obecnou analytickou logiku, která patří do společného jádra.

## 3. Schválený technologický základ

Podle ADR-003:

- **Python 3.13+:** hlavní jazyk aplikačního a analytického jádra.
- **PySide6 / Qt:** Windows GUI.
- **Typer + Rich:** CLI.
- **SQLite:** lokální databáze případů, metadat, událostí a korelačních vztahů.
- **Pydantic:** validace datových struktur, konfigurací a výměnných formátů.
- **Cryptography:** kryptografické operace potřebné pro integritu a ochranu dat.
- **Kotlin:** účelový nativní adaptér pro Android.
- **Swift:** účelový nativní adaptér pro iOS.

Jazyky C, C#, .NET, TypeScript, Mojo a Nim nejsou součástí schváleného technologického základu. Výběr knihoven a jejich verzí podléhá kontrole původu, údržby, licencí, zranitelností a kompatibility.

## 4. Logické komponenty

### 4.1 Presentation Layer

Zajišťuje GUI a vstupní rozhraní CLI. Zobrazuje stav úloh, případy a analytické výstupy. Neprovádí přímou akvizici ani samostatnou analýzu.

### 4.2 Application Core

Koordinuje případy, úlohy a komunikaci mezi moduly. Zajišťuje validaci vstupů a výstupů, správu konfigurace, životní cyklus úloh a jednotné chybové stavy.

### 4.3 Policy Enforcement Core

Vynucuje oprávnění, povolený rozsah operací, schválené akviziční metody a oddělení vyšetřovacího provozu od laboratorního výzkumu. Bezpečnostní pravidla musí být vynucována v jádru, nikoli pouze v GUI.

### 4.4 Device Intelligence Engine

Sestavuje technický profil zařízení z dostupných údajů, například výrobce, modelu, OS, verze bezpečnostních aktualizací, bezpečnostních vlastností, dostupných rozhraní a schopností akvizice.

Každý údaj musí nést zdroj, metodu získání, čas zjištění a stav dostupnosti.

### 4.5 Mobile Acquisition Engine

Koordinuje oprávněné získávání dat přes Android a iOS adaptéry. Musí zaznamenávat použitou metodu, oprávnění, čas, výsledek, omezení a chyby.

Výsledek akvizice musí rozlišovat alespoň úplné, částečné, neúspěšné a nedostupné získání. Nedostupnost nesmí být interpretována jako nulový výskyt artefaktů.

Standardní workflow nepředpokládá root, jailbreak, odemčení bootloaderu ani modifikaci chráněných systémových komponent.

### 4.6 Intelligence Engine

Zpracovává oprávněně získané artefakty a lokálně importované threat-intelligence zdroje. Odpovídá za validaci vstupů, parsování, normalizaci, obohacení, tvorbu analytických nálezů a jejich provenienci. Podrobný logický návrh je v [Intelligence Engine](intelligence-engine.md).

Specializované analytické moduly zahrnují:
- Bluetooth Intelligence;
- Location Intelligence;
- Telecom Metadata Analysis;
- Artifact Analysis;
- Vulnerability Intelligence;
- Spyware Detection.

Každý modul musí definovat datové vstupy a výstupy, podporované formáty, požadované schopnosti, limity, verzi pravidel a způsob reprodukce výsledku. Import CTI probíhá řízeně z lokálních balíčků; automatické síťové stahování ani odesílání dat případu není součástí základního provozu.

### 4.7 Correlation Engine

Propojuje normalizované události, entity, artefakty a analytické nálezy z více zdrojů. Odpovídá za kandidátní vztahy, časové korelace, rozpory, deduplikaci a dohledatelné vysvětlení vztahů. Podrobný logický návrh je v [Correlation Engine](correlation-engine.md).

Každý odvozený vztah musí uchovávat odkazy na vstupní artefakty, pravidlo nebo metodu propojení, provenienci a stav ověření. Korelace sama o sobě není důkazem totožnosti osoby, vlastnictví zařízení ani fyzické přítomnosti na místě.

#### 4.7.1 Grafová vrstva vztahů

Grafová vrstva je logickou reprezentací vztahů nad autoritativními záznamy v SQLite. Uzly odkazují na entity, události, důkazy a analytické nálezy pomocí stabilních UUID. Typované hrany uchovávají význam vztahu, provenienci, časovou platnost a metodu odvození. Každá analytická hrana nese víceúrovňové hodnocení: potvrzený, silně podložený, pravděpodobný, slabý nebo vyvrácený vztah. Hodnocení musí být podloženo vysvětlením, zdroji, rozpory a historií přezkumu; automatický modul nesmí sám označit vztah jako potvrzený.

GUI nabídne interaktivní průzkumník vztahů inspirovaný Obsidianem: rozbalování sousedních uzlů, filtrování podle typu a úrovně hodnocení a navigaci mezi grafem, časovou osou a detailem důkazu. Úrovně musí být rozlišitelné i jinak než barvou. Vyvrácené vztahy zůstávají zachovány pro audit. Graf je analytickou projekcí; vizuální blízkost, počet sousedních uzlů ani délka cesty nejsou důkazem příčinnosti, identity nebo vlastnictví. Podrobná pravidla hodnocení jsou v [ADR-005](decisions/ADR-005-data-model.md).

### 4.8 Timeline Engine

Normalizuje události do společné časové osy. Zachovává původní časovou hodnotu, původní časové pásmo, normalizovanou hodnotu, přesnost, zdroj a případnou časovou nejistotu.

### 4.9 Evidence Management

Spravuje originální data, pracovní kopie, kryptografické hashe, provenienci, auditní události a chain of custody. Podle ADR-004 jsou metadata i binární obsah originálních důkazů a pracovních kopií ukládány jako záznamy v lokální databázi SQLite; samostatné externí souborové úložiště důkazů není primárním úložištěm AGRAT.

Originální důkazní obsah je po přijetí neměnný z pohledu běžných analytických operací. Analytické moduly pracují pouze s oddělenými, evidovanými pracovními kopiemi. Každá pracovní kopie musí být dohledatelně svázána se zdrojovým důkazem a musí mít zaznamenanou metodu a čas vytvoření.

Při ukládání binárního obsahu musí Evidence Management koordinovat zápis BLOB dat a souvisejících metadat v transakci SQLite. Pro velké soubory musí používat streamované nebo inkrementální zpracování; nesmí bezdůvodně načítat celý obsah do paměti. Chyba nebo přerušení akvizice nesmí vytvořit záznam, který by vypadal jako úplně přijatý důkaz.

Konkrétní schéma tabulek, rozdělení originálů a pracovních kopií, BLOB API, limity velikosti a strategie zálohování/obnovy zůstávají otevřené.

### 4.10 Reporting Engine

Vytváří reporty, které oddělují fakta, analytické interpretace a závěry. Report uvádí zdroje, metody, časové údaje, míru jistoty, omezení a nedostupná data.

### 4.11 Research Laboratory

Oddělené prostředí pro autorizovaný výzkum zranitelností. Musí mít vlastní autorizaci, omezení cílového rozsahu, izolaci provádění a audit. Nesmí být cestou k provádění exploitů proti vyšetřovaným zařízením.

## 5. Datová vrstva

SQLite je schválená lokální databáze pro strukturovaná provozní a analytická data i pro binární obsah důkazních souborů. Podle ADR-004 se originální důkazy a pracovní kopie ukládají jako BLOB přímo v SQLite; databáze je primárním datovým kontejnerem případu. Pydantic zajišťuje validaci datových struktur na hranicích modulů a při importu/exportu.

Schválená volba BLOB v SQLite neznamená, že je již navrženo konkrétní schéma. Tabulky, vazby, indexace, migrace, pravidla velikosti a životní cyklus BLOB záznamů budou řešeny samostatně. Pro velké důkazy je nutné navrhnout inkrementální čtení a zápis a ověřit dopady na paměť, výkon, WAL, checkpointing, zálohování a obnovu.

Originální důkazní obsah a pracovní kopie musí zůstat logicky a oprávněními oddělené. Kryptografické operace využívají knihovnu Cryptography, ale konkrétní algoritmická politika a správa klíčů vyžadují samostatné rozhodnutí.

## 6. Logický tok práce

1. Uživatel založí případ.
2. Application Core a Policy Enforcement ověří oprávnění a rozsah.
3. Device Intelligence zjistí dostupné technické informace.
4. Acquisition Engine vyhodnotí podporované a oprávněné metody.
5. Získaná data jsou předána do Evidence Management; binární obsah a související metadata jsou uloženy transakčně v SQLite a je ověřena jejich integrita.
6. Analytické moduly zpracují pracovní kopie.
7. Correlation Engine propojí relevantní nálezy.
8. Timeline Engine vytvoří časovou rekonstrukci.
9. Reporting Engine připraví výstup.
10. Auditní a důkazní záznamy zůstávají součástí případu.

## 7. Základní hranice

- GUI a CLI přistupují k funkcím přes společné aplikační rozhraní.
- Akviziční a analytické operace podléhají Policy Enforcement.
- Originální důkazní data jsou v SQLite oddělena od pracovních kopií na úrovni datového modelu a oprávnění.
- Metadata a binární obsah důkazů jsou ukládány v SQLite v souladu s ADR-004.
- Výstup každého modulu musí být dohledatelný a verzovaný.
- Neznámý nebo nedostupný stav se nesmí automaticky považovat za bezpečný.
- Laboratorní výzkum je oddělen od vyšetřovacích případů.
- Mobilní adaptéry zpřístupňují pouze schválené nativní schopnosti a nepřebírají obecnou analytickou logiku.

## 8. Otevřená technická rozhodnutí

- Databázové schéma, migrace, indexace, retence a životní cyklus BLOB záznamů.
- Strategie inkrementálního BLOB I/O, zálohování, obnovy, WAL a práce s velkými databázemi.
- Interní API a komunikační model mezi aplikačním jádrem a mobilními adaptéry.
- Izolace a spouštění analytických modulů.
- Šifrování, správa klíčů, zálohování a obnova.
- Distribuce, aktualizace a podepisování aplikace.
- Konkrétní akviziční adaptéry a jejich schopnosti pro Android a iOS.
- Připnutí verzí runtime a závislostí, build a release proces.

## 9. Stav

DRAFT 0.4. Logický návrh respektuje schválený technologický základ ADR-003 a rozhodnutí o ukládání důkazů v ADR-004. Neuzavřené implementační detaily zůstávají předmětem samostatných rozhodnutí.

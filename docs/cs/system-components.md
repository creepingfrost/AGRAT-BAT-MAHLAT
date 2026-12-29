# AGRAT – Systémové komponenty

**Verze:** 0.2  
**Stav:** DRAFT – logický návrh s technologickým základem schváleným v ADR-003  
**Navazuje na:** Product Scope 0.1, ADR-001, ADR-002, ADR-003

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

### 4.6 Intelligence Engines

Specializované moduly pro:
- Bluetooth Intelligence;
- Location Intelligence;
- Telecom Metadata Analysis;
- Artifact Analysis;
- Vulnerability Intelligence;
- Spyware Detection.

Každý modul musí definovat datové vstupy, výstupy, podporované formáty, požadované schopnosti, limity, verzi analytických pravidel a způsob reprodukce výsledku.

### 4.7 Intelligence Correlation Engine

Propojuje nálezy z více zdrojů. Každá korelace musí uchovávat odkazy na vstupní artefakty, pravidlo nebo metodu propojení, míru jistoty a relevantní alternativní vysvětlení.

Korelace sama o sobě není důkazem totožnosti osoby, vlastnictví zařízení ani fyzické přítomnosti na místě.

### 4.8 Timeline Engine

Normalizuje události do společné časové osy. Zachovává původní časovou hodnotu, původní časové pásmo, normalizovanou hodnotu, přesnost, zdroj a případnou časovou nejistotu.

### 4.9 Evidence Management

Spravuje originální data, pracovní kopie, kryptografické hashe, manifesty, historii přístupu a chain of custody. Analytické moduly pracují s řízenými pracovními kopiemi, nikoli s nekontrolovaně měněným originálem.

### 4.10 Reporting Engine

Vytváří reporty, které oddělují fakta, analytické interpretace a závěry. Report uvádí zdroje, metody, časové údaje, míru jistoty, omezení a nedostupná data.

### 4.11 Research Laboratory

Oddělené prostředí pro autorizovaný výzkum zranitelností. Musí mít vlastní autorizaci, omezení cílového rozsahu, izolaci provádění a audit. Nesmí být cestou k provádění exploitů proti vyšetřovaným zařízením.

## 5. Datová vrstva

SQLite je schválená lokální databáze pro strukturovaná provozní a analytická data. Pydantic zajišťuje validaci datových struktur na hranicích modulů a při importu/exportu.

Toto rozhodnutí samo o sobě neurčuje databázové schéma, migrace, indexaci, umístění datových adresářů ani způsob ukládání velkých důkazních souborů. Tyto otázky budou řešeny samostatně.

Originální důkazní soubory a pracovní analytická data musí zůstat logicky oddělené. Kryptografické operace využívají knihovnu Cryptography, ale konkrétní algoritmická politika a správa klíčů vyžadují samostatné rozhodnutí.

## 6. Logický tok práce

1. Uživatel založí případ.
2. Application Core a Policy Enforcement ověří oprávnění a rozsah.
3. Device Intelligence zjistí dostupné technické informace.
4. Acquisition Engine vyhodnotí podporované a oprávněné metody.
5. Získaná data jsou předána do Evidence Management a je ověřena jejich integrita.
6. Analytické moduly zpracují pracovní kopie.
7. Correlation Engine propojí relevantní nálezy.
8. Timeline Engine vytvoří časovou rekonstrukci.
9. Reporting Engine připraví výstup.
10. Auditní a důkazní záznamy zůstávají součástí případu.

## 7. Základní hranice

- GUI a CLI přistupují k funkcím přes společné aplikační rozhraní.
- Akviziční a analytické operace podléhají Policy Enforcement.
- Originální důkazní data jsou oddělena od pracovních kopií.
- Výstup každého modulu musí být dohledatelný a verzovaný.
- Neznámý nebo nedostupný stav se nesmí automaticky považovat za bezpečný.
- Laboratorní výzkum je oddělen od vyšetřovacích případů.
- Mobilní adaptéry zpřístupňují pouze schválené nativní schopnosti a nepřebírají obecnou analytickou logiku.

## 8. Otevřená technická rozhodnutí

- Databázové schéma, migrace, indexace a retence.
- Interní API a komunikační model mezi aplikačním jádrem a mobilními adaptéry.
- Izolace a spouštění analytických modulů.
- Šifrování, správa klíčů, zálohování a obnova.
- Distribuce, aktualizace a podepisování aplikace.
- Konkrétní akviziční adaptéry a jejich schopnosti pro Android a iOS.
- Připnutí verzí runtime a závislostí, build a release proces.

## 9. Stav

DRAFT 0.2. Logický návrh respektuje schválený technologický základ ADR-003. Neuzavřené implementační detaily zůstávají předmětem samostatných rozhodnutí.

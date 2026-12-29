# AGRAT – Systémové komponenty

**Verze:** 0.1  
**Stav:** DRAFT – logický návrh, nikoli implementační specifikace  
**Navazuje na:** Product Scope 0.1, ADR-001

## 1. Účel

Dokument popisuje logické komponenty AGRAT, jejich odpovědnosti, hranice a vztahy. Konkrétní technologie, frameworky, databáze a protokoly zůstávají otevřenými rozhodnutími.

## 2. Cílová prostředí

### 2.1 Windows Desktop Application

AGRAT bude desktopová aplikace pro Windows se dvěma rozhraními:

- **GUI:** správa případů, konfigurace pracovních postupů, vizualizace nálezů, časové osy, evidence a reporty.
- **CLI:** automatizace, dávkové operace, skriptování, exporty a reprodukovatelné úlohy.

Obě rozhraní musí používat stejné aplikační služby a analytické jádro. GUI ani CLI nesmějí obsahovat samostatnou kopii analytické logiky.

### 2.2 Mobilní adaptéry

Android a iOS budou obsluhovány samostatnými platformními adaptéry. Adaptér zprostředkuje pouze schopnosti, které jsou na konkrétním zařízení a verzi systému dostupné a oprávněné.

Systém nesmí předpokládat stejné možnosti na všech zařízeních.

## 3. Logické komponenty

### 3.1 Presentation Layer

Zajišťuje GUI a vstupní rozhraní CLI. Zobrazuje stav úloh, případy a analytické výstupy. Neprovádí přímou akvizici ani samostatnou analýzu.

### 3.2 Application Core

Koordinuje případy, úlohy a komunikaci mezi moduly. Zajišťuje validaci vstupů a výstupů, správu konfigurace, životní cyklus úloh a jednotné chybové stavy.

### 3.3 Policy Enforcement Core

Vynucuje oprávnění, povolený rozsah operací, schválené akviziční metody a oddělení vyšetřovacího provozu od laboratorního výzkumu. Bezpečnostní pravidla musí být vynucována v jádru, nikoli pouze v GUI.

### 3.4 Device Intelligence Engine

Sestavuje technický profil zařízení z dostupných údajů, například výrobce, modelu, OS, verze bezpečnostních aktualizací, bezpečnostních vlastností, dostupných rozhraní a schopností akvizice.

Každý údaj musí nést zdroj, metodu získání, čas zjištění a stav dostupnosti.

### 3.5 Mobile Acquisition Engine

Koordinuje oprávněné získávání dat přes Android a iOS adaptéry. Musí zaznamenávat použitou metodu, oprávnění, čas, výsledek, omezení a chyby.

Výsledek akvizice musí rozlišovat alespoň úplné, částečné, neúspěšné a nedostupné získání. Nedostupnost nesmí být interpretována jako nulový výskyt artefaktů.

Standardní workflow nepředpokládá root, jailbreak, odemčení bootloaderu ani modifikaci chráněných systémových komponent.

### 3.6 Intelligence Engines

Specializované moduly pro:
- Bluetooth Intelligence;
- Location Intelligence;
- Telecom Metadata Analysis;
- Artifact Analysis;
- Vulnerability Intelligence;
- Spyware Detection.

Každý modul musí definovat datové vstupy, výstupy, podporované formáty, požadované schopnosti, limity, verzi analytických pravidel a způsob reprodukce výsledku.

### 3.7 Intelligence Correlation Engine

Propojuje nálezy z více zdrojů. Každá korelace musí uchovávat odkazy na vstupní artefakty, pravidlo nebo metodu propojení, míru jistoty a relevantní alternativní vysvětlení.

Korelace sama o sobě není důkazem totožnosti osoby, vlastnictví zařízení ani fyzické přítomnosti na místě.

### 3.8 Timeline Engine

Normalizuje události do společné časové osy. Zachovává původní časovou hodnotu, původní časové pásmo, normalizovanou hodnotu, přesnost, zdroj a případnou časovou nejistotu.

### 3.9 Evidence Management

Spravuje originální data, pracovní kopie, kryptografické hashe, manifesty, historii přístupu a chain of custody. Analytické moduly pracují s řízenými pracovními kopiemi, nikoli s nekontrolovaně měněným originálem.

### 3.10 Reporting Engine

Vytváří reporty, které oddělují fakta, analytické interpretace a závěry. Report uvádí zdroje, metody, časové údaje, míru jistoty, omezení a nedostupná data.

### 3.11 Research Laboratory

Oddělené prostředí pro autorizovaný výzkum zranitelností. Musí mít vlastní autorizaci, omezení cílového rozsahu, izolaci provádění a audit. Nesmí být cestou k provádění exploitů proti vyšetřovaným zařízením.

## 4. Logický tok práce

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

## 5. Základní hranice

- GUI a CLI přistupují k funkcím přes společné aplikační rozhraní.
- Akviziční a analytické operace podléhají Policy Enforcement.
- Originální důkazní data jsou oddělena od pracovních kopií.
- Výstup každého modulu musí být dohledatelný a verzovaný.
- Neznámý nebo nedostupný stav se nesmí automaticky považovat za bezpečný.
- Laboratorní výzkum je oddělen od vyšetřovacích případů.

## 6. Otevřená technická rozhodnutí

- Konkrétní podoba lokálního úložiště, databáze a správy dat.
- Programovací jazyk a technologický stack.
- Databáze, indexace a úložiště důkazů.
- Komunikační rozhraní a model interních API.
- Izolace a spouštění analytických modulů.
- Zálohování, šifrování a správa klíčů.
- Distribuce, aktualizace a podepisování aplikace.
- Konkrétní akviziční adaptéry pro Android a iOS.

Každé rozhodnutí bude samostatně projednáno a zaznamenáno v ADR.

## 7. Stav

DRAFT 0.1. Dokument popisuje logický návrh a neautorizuje konkrétní implementační volby.

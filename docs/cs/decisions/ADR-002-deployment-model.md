# ADR-002 – Provozní model: plně lokální

**Stav:** APPROVED  
**Datum rozhodnutí:** 2026-12-29  
**Rozsah:** provozní model, zpracování dat a umístění analytických komponent

## Kontext

AGRAT bude zpracovávat citlivá mobilní a forenzní data. Je proto nutné určit, zda bude jeho běžný provoz závislý na vzdálené infrastruktuře, serverech nebo cloudových službách.

## Zvažované varianty

- **A – Plně lokální:** aplikace, analytické komponenty, případy a důkazní data jsou provozovány a ukládány na pracovní stanici.
- **B – Hybridní:** lokální aplikace a data s volitelnými vzdálenými službami.
- **C – Serverový:** centrální server zajišťuje hlavní zpracování a ukládání, desktop funguje jako klient.

## Rozhodnutí

Vybrána varianta **A – Plně lokální provoz**.

AGRAT bude navržen jako samostatná Windows desktopová aplikace. Běžné vytváření případů, akvizice, analýza, korelace, správa důkazů a generování reportů nesmějí vyžadovat vzdálený server ani cloudovou službu.

### Závazné architektonické důsledky

- Aplikační a analytické komponenty běží lokálně na pracovní stanici.
- Případy a důkazní data jsou ukládány do lokálního úložiště pod kontrolou provozovatele.
- Základní pracovní postup musí být dostupný bez připojení k internetu.
- Automatické odesílání důkazů, telemetrie obsahující data případů nebo analytických výstupů na externí služby není povoleno.
- GUI a CLI používají lokální aplikační jádro.
- Bezpečnostní model musí počítat s fyzickým přístupem k pracovní stanici, oprávněními operačního systému, šifrováním úložiště a zálohováním.

## Co toto rozhodnutí samo o sobě neurčuje

Toto ADR neurčuje:
- konkrétní databázi ani formát lokálního úložiště;
- umístění datových adresářů;
- šifrovací algoritmy a správu klíčů;
- způsob zálohování a obnovy;
- zda bude možné ručně importovat aktualizační balíčky nebo threat-intelligence data získaná mimo AGRAT;
- zda některé budoucí funkce smějí volitelně komunikovat s externími zdroji.

Jakákoli volitelná síťová funkce musí být samostatně projednána, explicitně povolena a nesmí být podmínkou základního provozu. Automatické odesílání důkazních dat zůstává zakázáno.

## Důsledky

**Výhody**
- kontrola nad umístěním citlivých dat;
- žádná závislost na dostupnosti vzdálených služeb;
- možnost práce v izolovaném nebo offline prostředí;
- menší externí útočná plocha a jasnější hranice toku dat.

**Nevýhody a omezení**
- výpočetní a úložné nároky nese pracovní stanice;
- aktualizace a sdílení dat mezi analytiky vyžadují samostatně navržený proces;
- ztráta nebo porucha pracovní stanice může ohrozit dostupnost dat, pokud nebude správně řešeno zálohování;
- škálování na více uživatelů není součástí tohoto provozního modelu.

## Stav schválení

Uživatel schválil plně lokální provoz. Konkrétní úložiště, šifrování, zálohování a pravidla případné volitelné síťové komunikace zůstávají otevřenými rozhodnutími.

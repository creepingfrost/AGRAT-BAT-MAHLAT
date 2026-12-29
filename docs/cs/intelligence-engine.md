# AGRAT – Intelligence Engine

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Module: Intelligence" src="https://img.shields.io/badge/Module-Intelligence-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Mode: Local first" src="https://img.shields.io/badge/Mode-Local_first-0e8a70?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Akvizice](acquisition-engine.md) · [Korelace](correlation-engine.md) · [🇬🇧 English](../en/intelligence-engine.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Verze:** 0.1  
**Stav:** DRAFT – logický návrh  
**Primární odpovědnost:** příjem, normalizace, obohacení a vyhodnocení threat intelligence a digitálních artefaktů

## 1. Účel

Intelligence Engine převádí oprávněně získané zdroje, importované threat-intelligence balíčky a analytické artefakty do konzistentních, verzovaných a dohledatelných datových záznamů. Nepředstavuje autonomní rozhodovací autoritu: vytváří podklady, jejichž původ, metoda a omezení musí být viditelné analytikovi.

Engine pracuje lokálně v souladu s ADR-002. Síťové stahování ani automatické odesílání případových dat nejsou součástí základního provozního modelu.

## 2. Rozsah odpovědnosti

- import schválených lokálních souborů a CTI balíčků;
- parsování a normalizace podporovaných artefaktů;
- extrakce indikátorů a technických charakteristik;
- mapování známých technik a chování na referenční taxonomie, například MITRE ATT&CK;
- porovnávání s lokálními sadami IOC, CVE a dalšími verzovanými zdroji;
- vytváření analytických nálezů s proveniencí a stavem ověření;
- předávání strukturovaných výstupů Correlation Engine.

Mimo rozsah jsou neoprávněné získávání dat, vzdálené kompromitování zařízení, automatické spouštění exploitů a vydávání pouhé shody indikátoru za potvrzení kompromitace.

## 3. Logický tok zpracování

```mermaid
flowchart TD
    SRC[Oprávněný zdroj / lokální import] --> VALID[Validace vstupu a formátu]
    VALID --> PARSE[Parser podle typu artefaktu]
    PARSE --> NORM[Normalizace a typování]
    NORM --> ENRICH[Lokální CTI a referenční data]
    ENRICH --> FIND[Analytické nálezy]
    FIND --> PROV[Provenience a omezení]
    PROV --> STORE[Evidence / metadata v SQLite]
    STORE --> CORR[Correlation Engine]
```

Každý krok musí být reprodukovatelný. Parser nesmí potichu měnit původní obsah; původní důkaz zůstává spravován Evidence Management a normalizované hodnoty jsou odvozenými záznamy.

## 4. Vstupy a výstupy

| Vstup | Příklady | Výstup |
|---|---|---|
| Mobilní artefakty | systémové a aplikační exporty, diagnostické soubory | typované události a artefakty |
| Threat intelligence | lokální IOC, CVE katalogy, STIX/TAXII exporty získané mimo AGRAT | verzované indikátory a kontext |
| Referenční data | výrobce, model, verze OS, známé komponenty | normalizované charakteristiky |
| Výsledky parserů | extrahované řetězce, metadata, časové údaje | nálezy s odkazem na zdroj |

Podpora konkrétních formátů musí být deklarována verzí parseru. Neznámý formát se odmítne nebo uloží jako nezpracovaný vstup s jasným označením; nesmí se interpretovat odhadem.

## 5. Provenience a reprodukovatelnost

Každý odvozený záznam musí nést nebo odkazovat na:
- identifikátor zdrojového důkazu a případu;
- parser, jeho verzi a verzi schématu výstupu;
- čas zpracování a identifikaci běhu;
- použitá referenční data a jejich verzi;
- parametry zpracování a případné chyby;
- omezení, nejednoznačnosti a stav ověření.

Opakované spuštění stejné verze parseru nad stejným vstupem má být porovnatelné. Změna parseru nesmí přepsat starší analytický výsledek; vytvoří novou verzovanou derivaci.

## 6. Vyhodnocení a nejistota

Engine rozlišuje pozorovanou hodnotu, normalizovanou hodnotu, shodu s referenčním indikátorem a analytickou interpretaci. Tyto kategorie se nesmějí slévat do jediného příznaku „malware“ nebo „kompromitováno“.

Nález musí uvádět, co bylo skutečně pozorováno, jaké pravidlo nebo referenční zdroj bylo použito, jaká data chybí a co z výsledku nelze vyvozovat. Shoda s IOC nebo CVE sama o sobě neprokazuje zneužití zranitelnosti ani kompromitaci konkrétního zařízení.

## 7. Offline aktualizace znalostí

V souladu s lokálním provozním modelem se aktualizace CTI a referenčních dat provádějí řízeným importem. Balíček musí mít zdroj, datum vydání, verzi, kontrolu integrity a popis rozsahu. Import nesmí automaticky kontaktovat vzdálenou službu ani odesílat data případu.

Podpisy, kryptografický profil, přesný balíčkovací formát a proces důvěryhodnosti zdrojů zůstávají otevřenými rozhodnutími.

## 8. Bezpečnost a izolace

Vstupní soubory a CTI balíčky jsou nedůvěryhodná data. Parsery musí mít omezená oprávnění, limity velikosti a času a nesmějí spouštět obsažený kód. Chybný nebo škodlivě vytvořený vstup nesmí ohrozit databázi případu ani jiné moduly.

Konkrétní procesní izolace a sandboxovací model budou řešeny samostatným ADR.

## 9. Otevřená rozhodnutí

- prioritní seznam parserů a podporovaných formátů;
- schéma normalizovaných artefaktů a verzování;
- přesný model importu CTI a ověřování zdrojů;
- izolace parserů, limity zdrojů a obnova po chybě;
- pravidla deduplikace a řešení konfliktů;
- katalog analytických pravidel a jejich testování.

## 10. Stav

DRAFT 0.1. Dokument definuje odpovědnosti a bezpečnostní hranice Intelligence Engine. Neurčuje konečné API, schéma ani konkrétní implementaci parserů.


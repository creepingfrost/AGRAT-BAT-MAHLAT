# AGRAT – Integrita důkazů a kryptografický návrh

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/evidence-integrity.md)</p>

---

**Verze:** 0.1 · **Stav:** DRAFT – kryptografický návrh · **Závislosti:** ADR-002, ADR-003, ADR-004

## 1. Cíl

Zajistit ověřitelnou integritu originálních důkazů, dohledatelnou provenienci a bezpečné oddělení originálu, pracovní kopie a analytického výstupu. Tento dokument zatím nevybírá konkrétní hashovací algoritmus, šifrovací profil ani správu klíčů.

## 2. Model důvěry

AGRAT rozlišuje:
1. **Identitu obsahu** – zda se dvě posloupnosti bajtů shodují.
2. **Integritu v čase** – zda obsah odpovídá hodnotě vypočtené při přijetí nebo pozdějším ověření.
3. **Provenienci** – kdo, kdy, jak a z jakého zdroje obsah získal.
4. **Autenticitu zdroje** – zda lze doložit původ a důvěryhodnost zdrojového zařízení či exportu.

Hash sám o sobě nedokazuje pravost zdroje, zákonnost akvizice ani pravdivost interpretace.

## 3. Ingest a zapečetění originálu

Při ingestu musí systém:
- vytvořit záznam o zdroji, aktérovi, případu, metodě, čase a nástroji;
- streamovat obsah do transakčně koordinovaného BLOB zápisu;
- vypočítat kontrolní digest nad přesně definovaným bajtovým obsahem;
- zaznamenat velikost, typ detekovaný z obsahu, původní název jako nedůvěryhodná metadata a případné limity;
- ověřit úplnost zápisu a možnost obsah znovu přečíst;
- přepnout důkaz do stavu sealed pouze po úspěšné kontrole;
- při přerušení ponechat ingest jako incomplete/failed a nikdy jej nevydávat za úplný originál.

Hashování musí probíhat streamovaně. Systém nesmí vyžadovat načtení celého velkého souboru do paměti.

## 4. Originál, pracovní kopie a transformace

Originální BLOB je neměnný pro běžné operace. Analýza pracuje s oddělenou pracovní kopií nebo řízeným read-only streamem. Každá kopie/transformace zaznamená rodičovský důkaz, účel, nástroj a verzi, parametry, čas, digest vstupu a výstupu a výsledek validace. Parser nesmí zapisovat zpět do originálu.

## 5. Chain of custody

Řetězec předání zaznamenává každé převzetí, přístup, export, kontrolu integrity a změnu stavu. Záznam obsahuje aktéra, čas, akci, důvod, referenci na objekt a výsledek. Oprava chyby se provádí novou korekční událostí; historický záznam se nemaže ani nepřepisuje.

## 6. Kryptografické profily – otevřené volby

Samostatné ADR musí vybrat:
- hashovací algoritmus a případnou strategii více digestů;
- formát kanonického manifestu a jeho serializaci;
- šifrování databáze / důkazních BLOB a ochranu dočasných dat;
- správu, odvozování, ukládání, rotaci a obnovu klíčů;
- případné digitální podpisy manifestů a auditních checkpointů;
- kompatibilitu při změně kryptografického profilu.

Nesmí se zaměňovat hashování pro detekci změny, autentizovaný šifrovací režim pro důvěrnost/integritu šifrovaných dat a digitální podpis pro ověření držitele klíče.

## 7. Hranice hrozeb

Návrh musí počítat s chybným nebo škodlivým importem, pádem procesu, výpadkem napájení, poškozením média, kompromitací OS, lokálním administrátorem, manipulací se systémovým časem a ztrátou klíčů. Lokální aplikace nemůže sama garantovat integritu proti plně kompromitovanému hostitelskému OS nebo správci s úplnými právy; tato omezení musí být uvedena v reportu.

## 8. Akceptační podmínky

- Změna jediného bajtu po zapečetění vede k detekovatelnému nesouladu.
- Neúplný ingest nemůže získat stav sealed.
- Každá pracovní kopie odkazuje na originál a zaznamenává transformaci.
- Export obsahuje manifest a kontrolní údaje podle schváleného profilu.
- Ověření integrity je reprodukovatelné a výsledek je auditován.
- Ztráta nebo nedostupnost klíče je explicitní stav, nikoli tichá degradace.

## 9. Otevřené rozhodnutí

ADR pro hashovací algoritmus, šifrování a key management musí být schváleno před implementací produkčního Evidence Integrity modulu.

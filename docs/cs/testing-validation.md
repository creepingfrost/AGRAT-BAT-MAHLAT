# AGRAT – Testování a validace

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Quality: Verification" src="https://img.shields.io/badge/Quality-Verification-2563eb?style=flat-square"> <img alt="Scope: Defensive" src="https://img.shields.io/badge/Scope-Defensive-0e8a70?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [Datový model](data-model.md) · [🇬🇧 English](../en/testing-validation.md)</p>

<p align="center"><b>Navazující rozhodnutí:</b> [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Verze:** 0.1  
**Stav:** DRAFT – strategie kvality a ověřování  
**Rozsah:** desktopové jádro, CLI, GUI, mobilní adaptéry, akvizice, evidence a analytické moduly

## 1. Účel

Tento dokument stanovuje, jak ověřovat správnost, bezpečnost, reprodukovatelnost a důkazní integritu AGRAT. Testovací strategie musí ověřovat nejen to, že funkce vrací očekávaný výsledek, ale také to, že při chybě, neúplných datech nebo nedostatečných oprávněních nevytvoří zavádějící závěr.

Žádný testovací výsledek nesmí být prezentován jako důkaz absolutní bezpečnosti zařízení nebo úplnosti získaných dat.

## 2. Základní zásady

- testy jsou opakovatelné a mají verzované vstupy i očekávané výstupy;
- testovací data jsou syntetická, anonymizovaná nebo získaná s výslovným oprávněním;
- testy nesmějí používat reálné osobní údaje bez doloženého právního důvodu;
- každý bezpečnostně významný test zaznamená verzi aplikace, prostředí a výsledek;
- neúspěšný, přeskočený a neprovedený test jsou odlišné stavy;
- nedostupná schopnost nebo zdroj se nesmí hodnotit jako PASS;
- analytické testy kontrolují i falešně pozitivní a falešně negativní výsledky;
- změna parseru, pravidla nebo schématu vyžaduje regresní ověření.

## 3. Vrstvy testování

| Vrstva | Co ověřuje | Typické metody |
|---|---|---|
| Unit | izolovanou logiku | pytest, parametrizované testy |
| Component | parsery, adaptéry a služby | řízené fixture a mock rozhraní |
| Integration | spolupráci služeb a SQLite | transakční a integrační testy |
| Contract | datové formáty a rozhraní | Pydantic/JSON Schema, kompatibilita |
| End-to-end | uživatelské pracovní postupy | GUI a CLI scénáře |
| Security | hranice oprávnění a odolnost | negativní testy, fuzzing, dependency audit |
| Forensic integrity | zachování originálů a provenience | hash ověření, auditní rekonstrukce |
| Platform | rozdíly OS a zařízení | testovací matice Android/iOS/Windows |

Použitý testovací framework a přesné nástroje budou potvrzeny v technologickém a implementačním plánu. Uvedení pytest neznamená, že je již schválena kompletní sada závislostí.

## 4. Testování důkazního řetězce

Ověřit minimálně:
- originální obsah po ingestu nelze běžnými analytickými operacemi změnit;
- metadata a BLOB jsou uloženy atomicky nebo je neúplný ingest jednoznačně označen;
- pracovní kopie má dohledatelnou vazbu na originál;
- každá transformace uchovává nástroj, verzi, čas, parametry a výsledek;
- export a import zachovávají identifikátory a ověřitelnou integritu;
- přerušení procesu, nedostatek místa a chyba databáze nezanechají zdánlivě kompletní důkaz;
- záloha je ověřitelně obnovitelná a po obnově projde kontrolou konzistence.

Konkrétní hashovací algoritmus a kryptografický profil zůstávají otevřenými rozhodnutími. Testy musí být navrženy tak, aby algoritmus šel změnit bez ztráty historické informace o použité metodě.

## 5. Testování analytických modulů

Každý parser a analytické pravidlo musí mít:
- pozitivní fixture pro očekávaný nález;
- negativní fixture pro podobný, ale neodpovídající vstup;
- hraniční případy, poškozené a neúplné vstupy;
- testy neznámých verzí a nepodporovaných formátů;
- měření falešně pozitivních a falešně negativních výsledků, pokud je lze smysluplně určit;
- ověření provenience a reprodukovatelnosti.

Shoda s IOC, CVE nebo behaviorálním pravidlem nesmí být testem zaměněna za potvrzení kompromitace. Výsledek musí zachovat rozdíl mezi pozorováním a interpretací.

## 6. Bezpečnostní testy

Testovací sada musí pokrýt:
- odmítnutí nepovolených operací podle Authorization Engine a rozsahu cíle;
- nemožnost spouštět laboratorní testy proti vyšetřovacímu cíli bez samostatného oprávnění;
- nedůvěryhodné soubory, parser injection, path traversal a zneužití limitů zdrojů;
- práci s poškozenou databází a přerušenými transakcemi;
- bezpečné zacházení s tajnými údaji, logy a exporty;
- izolaci modulů a omezení jejich přístupu k případovým datům;
- kontrolu závislostí a reprodukovatelnost sestavení.

Aktivní testování zranitelností se provádí pouze v autorizované izolované laboratoři. Testovací infrastruktura nesmí umožnit zacílení náhodných veřejných systémů.

## 7. Platformní a capability testy

Pro Windows, Android a iOS musí existovat matice podporovaných verzí, zařízení, oprávnění a dostupných API. Test musí rozlišovat PASS, FAIL, UNKNOWN a NOT ACCESSIBLE podle bezpečnostního modelu AGRAT. Nedostupná telemetrie není negativní nález.

Mobilní testy musí ověřovat chování při zamčeném bootloaderu, bez rootu/jailbreaku a bez povinného ADB/USB debuggingu. Volitelné adaptéry nesmějí měnit chráněné komponenty zařízení.

## 8. Kritéria vydání

Vydání nesmí být považováno za připravené, pokud:
- existuje nevyřešená kritická chyba v důkazní integritě nebo řízení oprávnění;
- testy ochrany originálních důkazů selhávají;
- migrace nebo obnova mohou způsobit tichou ztrátu dat;
- bezpečnostní omezení lze obejít přes GUI, CLI nebo interní API;
- dokumentace a implementace se rozcházejí v bezpečnostně významném chování;
- neprovedené testy jsou vykazovány jako úspěšné.

Konkrétní prahové hodnoty pokrytí kódu, výkonnostní limity a podporované platformní matice budou stanoveny před prvním produkčním vydáním; samotné procento pokrytí není náhradou za kvalitní testy.

## 9. Testovací důkazy a audit

Každý běh testů musí zaznamenat identifikátor sestavení/commitu, verzi testovací sady, prostředí, čas, vstupní dataset, výsledek a relevantní logy. Výstupy musí být oddělené od vyšetřovacích důkazů a nesmějí do nich být omylem importovány.

## 10. Otevřená rozhodnutí

- testovací framework a CI strategie;
- požadované pokrytí a prahové hodnoty kvality;
- platformní testovací matice a fyzická zařízení;
- nástroje pro fuzzing, statickou analýzu a audit závislostí;
- testovací formát pro reprodukovatelné analytické fixture;
- proces bezpečnostního review před vydáním.

## 11. Stav

DRAFT 0.1. Dokument stanovuje testovací principy a minimální oblasti ověřování. Neprohlašuje žádnou implementaci za otestovanou ani neurčuje dosud neschválené nástroje a prahové hodnoty.


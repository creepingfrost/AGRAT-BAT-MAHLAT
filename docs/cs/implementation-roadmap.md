# AGRAT – Implementační plán a vstupní kritéria

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/implementation-roadmap.md)</p>

---

**Verze:** 0.1 · **Stav:** DRAFT – plán implementace · **Rozsah:** dokumentační výstup, nikoli potvrzení připravenosti k produkčnímu nasazení

## 1. Účel

Převést schválený architektonický základ do kontrolovatelných implementačních etap. Plán nesmí zaměnit existenci dokumentace za dokončenou implementaci, testování nebo bezpečnostní ověření.

## 2. Podmínky před zahájením implementace

Před produkčním vývojem musí být uzavřeny minimálně:
- ADR-005: úplný logický datový model a rozhodnutí o nejistých vztazích;
- ADR pro aplikační procesní model a interní API/IPC;
- ADR pro konkrétní databázové schéma, migrace, indexy a transakční pravidla;
- ADR pro hashování, šifrování a správu klíčů;
- ADR pro zálohování, obnovu, retenci a export;
- ADR pro model autorizace, sandbox a podpis modulů;
- ADR pro platformní rozsah a první sadu Android/iOS capabilities;
- ADR pro build, podepisování a distribuci.

Některé neblokující dokumentační a prototypové úkoly lze provádět dříve, pokud používají syntetická data a nemohou vytvářet falešný dojem produkční bezpečnosti.

## 3. Doporučené etapy

| Etapa | Výstup | Závislosti / exit criteria |
|---|---|---|
| 0 – Foundation closure | uzavřená ADR a baseline | schválené zásadní volby, žádné nevyřešené bezpečnostní rozpory |
| 1 – Repository & quality baseline | struktura Python projektu, lint, type checks, test runner, CI | reprodukovatelné prostředí a kontrola závislostí |
| 2 – Domain and contracts | doménové typy, UUID, DTO, error model, service ports | kontraktní testy a verzování |
| 3 – Persistence foundation | SQLite schema, migrace, transakce, case isolation | migrace/rollback testy, referenční integrita |
| 4 – Evidence core | BLOB ingest, sealing, working copies, chain of custody | přerušení ingestu, digest mismatch, recovery testy |
| 5 – Policy and audit core | autorizace, scope, mode separation, audit | negativní testy bypassu a fail-closed |
| 6 – Desktop shell | PySide6 GUI, Typer CLI nad stejnými službami | parity testy use-case operací |
| 7 – Artifact & intelligence | parser framework, normalizace, CTI/CVE import | provenance, schema validation, false-positive tests |
| 8 – Correlation & graph | typované hrany, nejistota, timeline, graph queries | reprodukovatelné korelace a vysvětlení |
| 9 – Mobile adapters | Android/Kotlin a iOS/Swift capabilities | testovací matice skutečných zařízení a oprávnění |
| 10 – Backup & release | zálohy, obnova, podpis, offline distribuce | úspěšný restore a release gates |
| 11 – Hardening | fuzzing, threat review, performance, usability | vyřešené kritické nálezy a doložené limity |

## 4. Doporučené pořadí prvního kódování

První implementační iterace má být neinvazivní a zaměřená na ověřitelné základy:
1. repozitář, struktura balíčku, konfigurace vývojového prostředí a automatické testy;
2. doménové typy a validace bez přístupu k reálnému zařízení;
3. SQLite bootstrap a migrace na syntetických datech;
4. auditní model a policy rozhraní s výchozím zamítnutím;
5. evidence ingest nad syntetickými soubory, bez předstírání finální kryptografické ochrany;
6. CLI use-cases a následně GUI nad stejnými aplikačními službami.

Produkční ingest skutečných důkazů nesmí začít před schválením kryptografického profilu, schématu a postupů obnovy.

## 5. Kvalitativní brány

Každá etapa musí mít:
- explicitní scope a ne-cíle;
- přijatelná a odmítnutá vstupní data;
- unit/integration/contract tests;
- bezpečnostní a privacy review;
- aktualizovanou českou i anglickou dokumentaci;
- seznam známých limitů a otevřených ADR;
- ověřitelné artefakty a reprodukovatelný příkaz pro testy.

## 6. Definition of Ready pro první implementační sprint

Sprint může začít, jakmile je schválen konkrétní rozsah sprintu, technické volby potřebné pro jeho úkoly, testovací kritéria a bezpečné syntetické testovací datasety. Není nutné předem uzavřít každý detail celého produktu, ale nesmí se implementovat nevyřešené kritické bezpečnostní nebo datové rozhodnutí jako hotová věc.

## 7. Co tento plán neslibuje

Plán nestanovuje datum vydání, velikost týmu, rozpočet, pokrytí všech zařízení ani garantovanou dostupnost dat z Android/iOS. Dostupnost mobilních artefaktů je podmíněna platformními API, oprávněním, verzí OS a konkrétním modelem zařízení.

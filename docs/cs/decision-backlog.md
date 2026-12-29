# AGRAT – Registr otevřených technických rozhodnutí

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Register: Open decisions" src="https://img.shields.io/badge/Register-Open_decisions-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Implementační plán](implementation-roadmap.md) · [🇬🇧 English](../en/decision-backlog.md)</p>

---

**Verze:** 0.1 · **Stav:** živý registr · **Účel:** zabránit tomu, aby se neprojednané technické volby omylem staly implementačními fakty.

## Jak registr používat

Každá položka je buď již schválené rozhodnutí, nebo otevřená otázka. Otevřená otázka se nesmí považovat za rozhodnutou na základě doporučení asistenta, příkladu v dokumentaci nebo technické preference, která nebyla potvrzena uživatelem. Po rozhodnutí vznikne nebo se aktualizuje ADR v češtině i angličtině.

## Schválená rozhodnutí

| ADR | Rozhodnutí | Stav |
|---|---|---|
| ADR-001 | Android + iOS; Windows desktop s GUI a CLI | APPROVED |
| ADR-002 | Plně lokální provoz, bez povinného cloudu | APPROVED |
| ADR-003 | Python 3.13+, PySide6, Typer/Rich, SQLite, Pydantic, Cryptography, Kotlin, Swift | APPROVED |
| ADR-004 | Metadata a důkazní BLOB v SQLite | APPROVED |

## Otevřená rozhodnutí – pořadí podle závislostí

| ID | Téma | Stav | Blokuje |
|---|---|---|---|
| ADR-005 | Kompletní datový model; nejistota vztahů; finální logické entity | PROPOSED | finální schéma a korelační implementaci |
| ADR-006 | Aplikační procesní model, interní API a IPC | OPEN | stabilní GUI/CLI a modulové kontrakty |
| ADR-007 | Fyzické SQLite schéma, migrace, indexy, WAL a transakce | OPEN | produkční persistence |
| ADR-008 | Hashovací algoritmus a manifest důkazů | OPEN | produkční evidence integrity |
| ADR-009 | Šifrování a správa klíčů | OPEN | produkční ukládání citlivých případů |
| ADR-010 | Zálohování, obnova, RPO/RTO, retence a export | OPEN | produkční provoz a obnova |
| ADR-011 | Role, oprávnění a právní autorizační kontext | OPEN | produkční akvizice |
| ADR-012 | Sandbox modulů, podpisy a capability model | OPEN | spouštění nedůvěryhodných/rozšiřitelných modulů |
| ADR-013 | Android/iOS minimální verze a první sada capabilities | OPEN | konkrétní mobilní akviziční adaptéry |
| ADR-014 | Windows balení, code signing, offline update a distribuce | OPEN | distribuce release |

## Neuzavřená část ADR-005

Uživatel již vybral hybridní atributy událostí, interní INTEGER ID + externí UUID a grafovou vrstvu nad SQLite. Zbývá rozhodnout, jak se budou klasifikovat nejisté vztahy v grafu:

1. zobrazovat pouze potvrzené vztahy;
2. zobrazovat potvrzené i podezřelé vztahy s odlišným stylem;
3. používat víceúrovňové hodnocení, například potvrzené, silně podložené, pravděpodobné, slabé a vyvrácené, s vysvětlením a proveniencí.

Toto rozhodnutí nebylo učiněno. ADR-005 proto zůstává PROPOSED. Doporučení v předchozí diskusi není schválením.

## Co lze připravovat bez uzavření všech ADR

Bezpečné prototypování lze provádět nad syntetickými daty: struktura Python balíčku, lint/type-check/test harness, doménové typy, DTO, návrh CLI a základní GUI shell. Tyto práce však nesmějí vytvářet produkční důkazní úložiště, spouštět mobilní akvizici ani deklarovat finální kryptografickou ochranu.

## Pravidlo změny

Každé ADR musí obsahovat kontext, varianty, výhody/nevýhody, rozhodnutí, důsledky, stav a vazby na související dokumenty. Schválení jedné volby automaticky neschvaluje navazující volby. Česká a anglická verze se mění společně.

# AGRAT – Build, podepisování a distribuce

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/release-engineering.md)</p>

---

**Verze:** 0.1 · **Stav:** DRAFT – release specifikace · **Závislosti:** ADR-002, ADR-003

## 1. Cíl

Definovat reprodukovatelný a kontrolovatelný proces sestavení Windows desktopové aplikace a případných mobilních adaptérů. Dokument nevybírá konkrétní packager, instalační technologii ani certifikační autoritu.

## 2. Zásady sestavení

- Sestavení musí být reprodukovatelné z verzovaného zdrojového kódu a deklarovaných závislostí.
- Každý release má jednoznačnou verzi, commit, seznam závislostí a build metadata.
- Závislosti se instalují z důvěryhodných zdrojů a jejich verze jsou uzamčené.
- Release artefakty se vytvářejí odděleně od pracovního prostředí a nesmí obsahovat tajné klíče, testovací data ani lokální důkazy.
- Build pipeline nesmí automaticky přistupovat k případovým databázím.
- Release nesmí být označen jako ověřený bez úspěšných testů a kontroly artefaktu.

## 3. Windows desktop

Primární distribuce je Windows desktopová aplikace s GUI PySide6 a CLI Typer/Rich nad společným Python jádrem. Instalace musí:
- uvést verzi, vydavatele a požadovaná oprávnění;
- instalovat pouze deklarované součásti;
- oddělit aplikační binárky od uživatelských případových dat;
- umožnit bezpečnou aktualizaci a odinstalaci bez automatického smazání případů;
- nevytvářet skryté služby, persistence ani síťové listenery bez samostatného schválení.

## 4. Podpis a integrita

Podpisové klíče musí být odděleny od zdrojového repozitáře a běžného vývojového prostředí. Přístup k nim je omezený a auditovaný. Každý distribuovaný artefakt musí mít ověřitelný podpis nebo schválený kontrolní manifest. Neplatný podpis, nesoulad digestu nebo neznámý vydavatel vede k odmítnutí instalace/aktualizace.

Konkrétní code-signing certifikát, úložiště klíčů, timestamping a proces obnovy klíče jsou otevřené volby.

## 5. Aktualizace a offline režim

Základní provoz zůstává offline. Aktualizace může být stažena odděleně a ručně importována jako ověřený balíček. Automatický updater ani přímé síťové stahování nejsou schváleny bez samostatného ADR. Před aktualizací se ověří podpis, digest, verze, kompatibilita schématu a možnost obnovy. Aktualizace nesmí automaticky migrovat jedinou kopii produkční databáze bez zálohy.

## 6. Verze a kompatibilita

Release identifikuje verzi aplikace, API kontraktů, databázového schématu, parserů, pravidel a kryptografického profilu. Kompatibilita se vyhodnocuje explicitně. Nepodporovaná migrace musí být odmítnuta bez poškození dat. Downgrade aplikace nesmí být povolen, pokud by vedl k nevratné změně databáze.

## 7. Release gates

Před vydáním musí být splněno:
- code review a čistý release commit;
- unit, integration, security a evidence-integrity testy;
- kontrola závislostí a licencí;
- test instalace, aktualizace, odinstalace a obnovy;
- ověření podpisu a digestu;
- kontrola, že balíček neobsahuje tajemství ani případová data;
- vytvoření release notes s omezeními a známými problémy.

## 8. Otevřená rozhodnutí

ADR musí určit packager/installer, podepisování Windows a mobilních komponent, offline update workflow, kanál distribuce, podporované verze Windows, strategii rollbacku a release automation.

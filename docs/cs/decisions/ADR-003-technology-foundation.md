# ADR-003 – Programovací jazyk a technologický základ

**Stav:** APPROVED  
**Datum rozhodnutí:** 2026-12-29  
**Rozsah:** hlavní jazyk, desktopové rozhraní, CLI, lokální databáze, validace dat, kryptografické operace a mobilní adaptéry

## Kontext

AGRAT potřebuje jednotný technologický základ pro plně lokální Windows aplikaci s grafickým rozhraním a CLI, sdíleným aplikačním a analytickým jádrem a samostatnými adaptéry pro Android a iOS.

Technologická volba musí podporovat forenzní zpracování, reprodukovatelnost, práci offline, kontrolu nad závislostmi a dlouhodobou udržovatelnost. Samotný programovací jazyk ani framework nejsou bezpečnostní zárukou; bezpečnost musí být zajištěna architekturou, řízením oprávnění, izolací, správou závislostí, testováním a auditovatelností.

## Zvažované směry

V průběhu návrhu byly diskutovány Python, C#/.NET, TypeScript s alternativním runtime a další kompilované jazyky. Pro tento projekt byl vybrán Python jako hlavní jazyk. C, C#, .NET, TypeScript, Mojo a Nim nejsou součástí schváleného hlavního technologického základu.

## Rozhodnutí

Schválená technologická sestava AGRAT je následující:

| Oblast | Technologie | Odpovědnost |
|---|---|---|
| Hlavní jazyk | **Python 3.13+** | Aplikační a analytické jádro, akvizice, forenzní moduly, korelace a threat intelligence |
| Windows GUI | **PySide6 / Qt** | Desktopové grafické rozhraní |
| CLI | **Typer + Rich** | Příkazové rozhraní, automatizace a strukturované terminálové výstupy |
| Lokální databáze | **SQLite** | Případy, metadata, události a korelační vztahy |
| Validace dat | **Pydantic** | Validace datových struktur, konfigurací a výměnných formátů |
| Kryptografické operace | **Cryptography** | Kryptografické primitivy a operace potřebné pro integritu a ochranu dat |
| Android adaptér | **Kotlin** | Nativní integrace pouze tam, kde potřebné Android API nebo oprávnění nejsou dostupné z Pythonu |
| iOS adaptér | **Swift** | Nativní integrace pouze tam, kde potřebné iOS API nebo oprávnění nejsou dostupné z Pythonu |

Python bude hlavním jazykem aplikačního a analytického jádra. GUI a CLI budou používat stejné aplikační služby a nesmějí obsahovat duplicitní implementaci analytické logiky.

Kotlin a Swift jsou povoleny pouze jako účelové platformní adaptéry pro mobilní operační systémy. Neznamenají změnu hlavního jazyka projektu ani přesun analytického jádra do těchto jazyků.

## Závazné hranice

- **C, C#, .NET, TypeScript, Mojo a Nim nejsou součástí schváleného technologického základu.**
- Python zůstává hlavním jazykem desktopové aplikace, aplikačního jádra a analytických modulů.
- PySide6 / Qt zajišťuje Windows GUI; Typer + Rich zajišťují CLI.
- GUI a CLI používají společné aplikační služby a stejné bezpečnostní kontroly.
- SQLite je schválená lokální databáze. Konkrétní schéma, migrace, indexace a pravidla uchovávání dat budou řešeny samostatně.
- Kotlin a Swift se používají pouze pro nezbytnou nativní mobilní integraci. Rozsah jejich použití musí být zdůvodněn konkrétním omezením platformy.
- Žádná z uvedených knihoven ani jazyků nesmí obcházet Policy Enforcement Core.
- Závislosti musí být verzované, kontrolované a získávané z důvěryhodných zdrojů. Jejich původ a verze musí být dohledatelné.
- Kryptografická knihovna sama neurčuje bezpečnostní protokol, algoritmickou politiku ani správu klíčů; tyto otázky vyžadují samostatná rozhodnutí.
- Minimální verze Pythonu je stanovena na 3.13. Konkrétní podporovaná minor verze, způsob připnutí runtime a aktualizační politika budou definovány v rámci build a release procesu.

## Důsledky

**Výhody**
- jednotný hlavní jazyk pro aplikační a analytickou logiku;
- sdílení aplikačních služeb mezi GUI a CLI;
- lokální databáze bez povinné serverové infrastruktury;
- možnost oddělit platformně specifické mobilní funkce od společného jádra;
- využití zavedeného ekosystému pro analytiku, validaci dat a forenzní zpracování.

**Omezení a rizika**
- Python runtime a jeho závislosti rozšiřují distribuovaný balík a vyžadují disciplinovanou správu dodavatelského řetězce;
- dostupnost mobilních funkcí bude omezena bezpečnostním modelem Androidu a iOS;
- nativní adaptéry Kotlin a Swift přinášejí samostatné buildovací a testovací požadavky;
- použití PySide6 / Qt vyžaduje ověřit licenční podmínky, způsob distribuce a kompatibilitu cílových systémů;
- výběr technologie sám o sobě nezaručuje bezpečnost, integritu ani forenzní správnost výsledků.

## Co toto ADR neurčuje

Toto rozhodnutí neurčuje:
- přesnou strukturu repozitáře a balíčkování modulů;
- interní API a komunikační protokol mezi jádrem a mobilními adaptéry;
- databázové schéma, migrace a pravidla retence;
- konkrétní šifrovací profily, správu klíčů a šifrování celého úložiště;
- strategii zálohování a obnovy;
- konkrétní způsob balení, podepisování a aktualizace aplikace;
- přesný seznam a verze jednotlivých třetích stran.

Tyto oblasti budou projednány v samostatných ADR nebo implementačních specifikacích.

## Stav schválení

Technologický základ uvedený v tomto ADR je **schválen**. Je závazným výchozím bodem pro navazující návrh a implementaci AGRAT. Změna hlavního jazyka nebo uvedených základních technologií vyžaduje nové, výslovně schválené rozhodnutí.

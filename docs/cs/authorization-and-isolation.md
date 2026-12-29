# AGRAT – Autorizace a izolace modulů

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/authorization-and-isolation.md)</p>

---

**Verze:** 0.1 · **Stav:** DRAFT – bezpečnostní specifikace · **Požadavky:** R-002, R-003, R-005, R-006

## 1. Bezpečnostní invariant

Žádný modul nesmí sám rozhodnout, že smí pracovat s cílem nebo spustit citlivou operaci. Povolení vydává centrální Policy Enforcement Core na základě identity aktéra, případu, doloženého oprávnění, režimu, cílového rozsahu, schopností a rizika operace. UI přepínač ani konfigurační soubor nejsou autorizační hranicí.

## 2. Oddělené provozní režimy

| Režim | Účel | Povolené operace | Zakázané operace |
|---|---|---|---|
| INVESTIGATION | oprávněná forenzní práce | import, podporovaná akvizice, analýza, korelace, report | exploitace cíle, skryté sledování, obcházení ochrany |
| LAB_RESEARCH | výzkum zranitelností | laboratorní testy a PoC v izolovaném scope | přístup k vyšetřovacím cílům a produkčním datům |
| MAINTENANCE | správa lokální instalace | ověřené aktualizace, zálohy, diagnostika | akvizice a analytické operace mimo vymezený úkon |

Režimy nejsou pouhé štítky. Každý má oddělené oprávnění, datový kontext, povolené moduly a audit. Přechod režimu musí být explicitní a zaznamenaný.

## 3. Autorizační kontext

Rozhodnutí policy musí vyhodnotit alespoň:
- identitu a roli operátora;
- aktivní případ a jeho stav;
- písemné nebo jinak doložené oprávnění a dobu platnosti;
- identifikaci cílového zařízení/zdroje a přesný povolený scope;
- požadovanou operaci a její účel;
- dostupné schopnosti a požadovaná oprávnění;
- režim INVESTIGATION / LAB_RESEARCH / MAINTENANCE;
- stav modulu, jeho podpis/verzi a schválené capability;
- případné limity času, dat a počtu pokusů.

Chybějící, neplatný nebo rozporný údaj znamená zamítnutí citlivé operace. Systém zaznamená důvod, nikoli citlivý obsah, který není nutný pro audit.

## 4. Vynucení scope

Scope musí být strojově vyhodnotitelný a svázaný s konkrétním oprávněním. U laboratorního výzkumu zahrnuje povolená zařízení, síťové segmenty nebo laboratorní prostředky, povolené testovací kategorie, časové okno a limity. Cíl mimo scope musí být odmítnut před spuštěním modulu. Scope nelze rozšířit samotným modulem ani změnou argumentu příkazové řádky.

## 5. Izolace modulů

Moduly se registrují v manifestu s ID, verzí, vydavatelem, hashem balíčku, požadovanými capabilities, oprávněními, vstupními/výstupními schématy a deklarovanými vedlejšími účinky. Neznámý nebo neověřený modul se nespustí.

Požadovaná izolace:
- oddělený pracovní kontext a dočasná data;
- explicitní přístup pouze k přiděleným důkazům a případům;
- žádný přímý přístup k libovolnému souborovému systému nebo databázi;
- omezené CPU, paměť, čas a velikost vstupu/výstupu;
- žádná síťová komunikace v běžném vyšetřovacím režimu, pokud nebyla samostatně schválena;
- bezpečné ukončení a likvidace dočasných dat;
- audit spuštění, verze modulu, vstupních referencí, výstupů a chyb.

Konkrétní sandbox technologie zůstává otevřená. Python proces nebo plugin nelze považovat za bezpečnostně izolovaný pouze proto, že má samostatný modul nebo balíček.

## 6. Ochrana proti záměně režimu

- LAB_RESEARCH nesmí načítat aktivní vyšetřovací databáze jako implicitní vstup.
- INVESTIGATION nesmí spouštět laboratorní exploit nebo PoC.
- Laboratorní dataset musí být syntetický, veřejný nebo výslovně autorizovaný.
- Přenos dat mezi režimy vyžaduje explicitní export/import, kontrolu a audit.
- Chybějící policy služba, poškozený manifest nebo neznámý stav znamená fail-closed.

## 7. Auditní události

Audit zaznamená aktéra, čas, režim, případ/lab kontext, modul a verzi, požadovanou operaci, scope reference, policy rozhodnutí, výsledek, omezení a vazbu na důkaz. Audit nesmí obsahovat tajné klíče ani zbytečný obsah soukromých artefaktů. Auditní záznamy nesmí být běžnými moduly přepisovány.

## 8. Testovatelné akceptační podmínky

- UI bypass neumožní obejít policy gate.
- Neplatné nebo expirované oprávnění zablokuje akvizici.
- Cíl mimo scope se odmítne před spuštěním modulu.
- Laboratorní modul nemá přístup k vyšetřovacím případům bez explicitního řízeného exportu.
- Neověřený modul se nespustí.
- Selhání autorizační služby vede k zamítnutí, nikoli k povolení.
- Každé rozhodnutí lze zpětně rekonstruovat z auditních metadat.

## 9. Otevřená rozhodnutí

Samostatné ADR musí určit model rolí a oprávnění, způsob evidence právního titulu, konkrétní procesní/OS sandbox, podepisování modulů, správu klíčů a bezpečnostní model lokálního administrátora.

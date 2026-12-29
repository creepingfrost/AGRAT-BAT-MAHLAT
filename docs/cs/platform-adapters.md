# AGRAT – Mobilní platformní adaptéry

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/platform-adapters.md)</p>

---

**Verze:** 0.1 · **Stav:** DRAFT – platformní specifikace · **Požadavky:** R-001, R-002, R-003, R-004

## 1. Účel

Definovat hranice Android a iOS adaptérů. Adaptéry poskytují pouze oficiálně dostupné, uživatelem nebo oprávněným operátorem povolené schopnosti. Nejsou nástrojem pro obcházení sandboxu, získávání skrytých dat ani kompromitaci zařízení.

## 2. Společný kontrakt adaptéru

Každý adaptér musí poskytovat:
- identitu platformy a verzi adaptéru;
- zjištěný model, verzi OS/build a zdroj každého údaje;
- seznam capabilities se stavem AVAILABLE, UNAVAILABLE, REQUIRES_PERMISSION, UNSUPPORTED nebo UNKNOWN;
- požadovaná oprávnění a vysvětlení jejich účelu;
- podporované akviziční metody a očekávaný typ výstupu;
- omezení daná verzí OS, výrobcem, regionem a stavem zařízení;
- strukturovaný výsledek, auditní metadata a explicitní chybové stavy.

UNKNOWN se nikdy nepovažuje za AVAILABLE. Adaptér nesmí tvrdit, že získal data, která platformní API neposkytlo.

## 3. Android adaptér – Kotlin

Android adaptér je účelová nativní vrstva pro API, která nelze bezpečně nebo podporovaně využít z Pythonu. Návrh musí respektovat Android permission model, scoped storage, sandbox aplikací, Verified Boot a omezení jednotlivých verzí.

ADB/USB debugging je volitelné a vyžaduje explicitní aktivaci a souhlas. Doprovodná aplikace je rovněž volitelná, její instalace musí být viditelná a odinstalovatelná. Nesmí se používat root, odemčení bootloaderu, exploitace, skrytá perzistence ani obcházení ochrany.

## 4. iOS adaptér – Swift

iOS adaptér je účelová nativní vrstva pro oficiální iOS API a podporované exportní/diagnostické mechanismy. Návrh musí respektovat sandbox, entitlementy, privacy permissions, podpis aplikací a omezení platformy. Nesmí předpokládat přístup k datům jiných aplikací, chráněným systémovým oblastem nebo interním diagnostickým rozhraním bez oficiálního oprávnění.

Jailbreak, odemykání zabezpečení, instalace skrytých profilů nebo obcházení systémových omezení nejsou součástí AGRAT.

## 5. Capability discovery

Detekce musí být verzovaná a reprodukovatelná. Každý údaj nese zdroj, čas zjištění, metodu, stav a případnou nejistotu. Rozdíl mezi „neexistuje“, „API nepodporuje“, „uživatel nepovolil“ a „nelze zjistit“ musí zůstat zachován.

Capability matrix musí být vedena podle konkrétních kombinací platformy, verze OS, výrobce/modelu a způsobu připojení. Obecné tvrzení „Android podporuje“ nebo „iOS podporuje“ není dostatečné.

## 6. Životní cyklus připojení

1. Identifikovat platformu a zařízení bez změny jeho konfigurace.
2. Zobrazit operátorovi identitu, požadovaná oprávnění a limity.
3. Ověřit oprávnění a scope.
4. Zjistit capabilities.
5. Sestavit plán pouze z dostupných a povolených metod.
6. Provést vybranou akvizici a evidovat odmítnutí či omezení.
7. Předat výstup do Evidence Management.
8. Korektně ukončit relaci a zaznamenat stav zařízení, pokud jej metoda změnila.

## 7. Bezpečnost a soukromí

Adaptér získává jen data nutná pro definovaný účel a rozsah. Citlivé hodnoty nesmí být zapisovány do běžných logů. Žádné automatické odesílání dat na vzdálenou službu. Oprávnění musí být minimální, odvolatelná a vysvětlená. Operátor musí vidět, co bude získáváno, a výsledek včetně toho, co získat nešlo.

## 8. Akceptační podmínky

- Běžná funkčnost nevyžaduje root, jailbreak ani odemčení bootloaderu.
- Nedostupná API capability se zobrazí jako nedostupná, nikoli jako prázdný úspěch.
- Každý získaný artefakt má zdroj a akviziční provenienci.
- Odmítnuté oprávnění vede k omezenému výsledku nebo zamítnutí, nikoli k obcházení.
- Capability matrix je testována na konkrétních podporovaných kombinacích.
- Selhání adaptéru nepoškodí ani nepřepíše originální důkazní data.

## 9. Otevřená rozhodnutí

ADR musí určit podporované minimální verze Android/iOS, seznam prvních akvizičních metod, komunikační transport, distribuci případné companion aplikace, správu podpisů a testovací zařízení.

# AGRAT – Rozsah produktu

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center">
<img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"> <img alt="Desktop: Windows" src="https://img.shields.io/badge/Desktop-Windows-0078d4?style=flat-square"> <img alt="Mobile targets: Android + iOS" src="https://img.shields.io/badge/Mobile_targets-Android_%2B_iOS-3a7d44?style=flat-square">
</p>

<p align="center">[← Domů projektu](../../README.md) · [Rozsah produktu](product-scope.md) · [Systémové komponenty](system-components.md) · [🇬🇧 English](../en/product-scope.md)

**Architektonická rozhodnutí:** [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Verze:** 0.2  
**Stav:** DRAFT – k projednání a schválení  
**Jazyk:** Čeština  
**Požadavek:** R-007 – plnohodnotná česká a anglická dokumentace

## 1. Účel

AGRAT je navrhovaná modulární platforma pro mobilní digitální forenziku, oprávněné získávání digitálních dat, bezpečnostní výzkum, threat intelligence a korelaci digitálních stop.

Platforma má sjednocovat data z mobilních zařízení a dalších oprávněně dostupných zdrojů. Jejím účelem je vytvářet dohledatelné, reprodukovatelné a technicky podložené analytické výstupy.

## 2. Cíle produktu

- Zjišťovat technické schopnosti a bezpečnostní stav podporovaných mobilních zařízení.
- Získávat data pouze prostřednictvím oprávněných a zdokumentovaných metod.
- Analyzovat systémové, aplikační a další digitální artefakty.
- Vyhodnocovat známé zranitelnosti a bezpečnostní indikátory.
- Detekovat známky kompromitace a známé rodiny spyware.
- Korelovat události a metadata z více nezávislých zdrojů.
- Rekonstruovat časové a prostorové souvislosti při zachování nejistoty.
- Zachovávat integritu důkazního materiálu a chain of custody.
- Vytvářet srozumitelné, reprodukovatelné a přezkoumatelné reporty.

## 3. Cílové platformy

### 3.1 Desktopové prostředí

Primární desktopovou platformou je Windows. AGRAT bude poskytován jako desktopová aplikace s grafickým uživatelským rozhraním (GUI) a příkazovým rozhraním (CLI).

GUI a CLI budou používat společné aplikační a analytické jádro. Schválený technologický základ je Python 3.13+; Windows GUI používá PySide6 / Qt a CLI používá Typer + Rich. Další schválené technologie a hranice mobilních adaptérů jsou uvedeny v ADR-003. Způsob balení, podepisování a distribuce zůstává otevřeným technickým rozhodnutím.

### 3.2 Analyzované mobilní platformy

Cílovými mobilními platformami jsou Android a iOS. Jejich podpora bude realizována platformově specifickými adaptéry v Kotlinu pro Android a Swiftu pro iOS, a to pouze tam, kde potřebná nativní API nebo oprávnění nejsou dostupné z Pythonu.

Podpora obou platforem neznamená shodné akviziční možnosti. Dostupnost dat závisí na verzi OS, výrobci, konfiguraci zařízení, oprávněních, dostupných rozhraních a právním titulu k získání dat.

## 4. Funkční rozsah

Navrhované funkční oblasti:

1. Device Intelligence – technický profil zařízení a dostupné schopnosti.
2. Mobile Acquisition – oprávněné získávání dostupných dat.
3. Bluetooth Intelligence – analýza oprávněně získaných Bluetooth událostí a metadat.
4. Location Intelligence – analýza dostupných lokalizačních artefaktů a záznamů.
5. Telecom Metadata Analysis – analýza oprávněně získaných provozních metadat bez odposlechu obsahu komunikace.
6. Artifact Analysis – analýza souborů, databází, logů a aplikačních artefaktů.
7. Vulnerability Intelligence – korelace CVE, bezpečnostních bulletinů a technických informací.
8. Spyware Detection – detekce známých indikátorů a podezřelých artefaktů.
9. Intelligence Correlation – korelace nálezů z více zdrojů.
10. Timeline Reconstruction – časová rekonstrukce událostí.
11. Evidence Management – správa důkazů, integrity a chain of custody.
12. Forensic Reporting – tvorba přezkoumatelných reportů.
13. Policy Enforcement – vynucení bezpečnostních a oprávňovacích pravidel.
14. Research Laboratory – oddělené prostředí pro autorizovaný výzkum zranitelností.

Uvedený seznam je návrhem rozsahu, nikoli potvrzeným pořadím implementace.

## 5. Bezpečnostní a právní hranice

AGRAT nesmí sloužit k neoprávněnému sledování, tajnému sběru soukromých údajů, obcházení zabezpečení nebo pronikání do cizích zařízení.

Akvizice musí mít doložitelný právní titul nebo jiné odpovídající oprávnění a musí zůstat v jeho rozsahu. Souhlas uživatele v aplikaci sám o sobě nenahrazuje právní oprávnění.

Aktivní výzkum zranitelností a exploit PoC jsou odděleny od vyšetřovacích operací a smějí probíhat pouze v autorizovaném, kontrolovaném laboratorním prostředí.

## 6. Zásady důkazní integrity

- Originální získaná data musí být oddělena od pracovních kopií.
- Metoda, čas, zdroj a kontext získání musí být zaznamenány.
- Integrita musí být ověřitelná kryptografickými hashi.
- Analytické závěry musí odkazovat na konkrétní vstupní artefakty.
- Systém musí rozlišovat potvrzené nálezy, podezření, nepotvrzené indikátory a nedostatečná data.
- Nedostupná data nesmějí být vykládána jako důkaz bezpečného stavu.
- Žádný výstup nesmí tvrdit absolutní nepřítomnost kompromitace.

## 7. Výstup produktu

Výstupem práce bude strukturovaný případ obsahující zdrojová data, záznamy o jejich získání, kontrolu integrity, analytické nálezy, korelace, časovou osu, omezení analýzy a závěrečný report.

Každý závěr musí být dohledatelný ke konkrétním důkazům, použité metodě a známým omezením.

## 8. Mimo rozsah

Následující činnosti jsou mimo přípustný rozsah AGRAT:

- neoprávněné získávání dat z cizích zařízení;
- skryté sledování nebo tajná instalace monitorovacího softwaru;
- obcházení zámků, účtů nebo bezpečnostních kontrol za účelem neoprávněného přístupu;
- vzdálené spouštění exploitů proti vyšetřovaným zařízením;
- vydávání korelace za automatický důkaz identity nebo viny.

## 9. Otevřené otázky

- Přesné podporované verze Androidu a iOS.
- Rozsah podporovaných a oprávněných akvizičních metod pro jednotlivé platformy.
- Priorita modulů a jejich pořadí ve vývojových etapách.
- Datové schéma, migrace, indexace a limity práce s BLOB podle ADR-004 a ADR-005.
- Šifrování, správa klíčů, zálohování a obnova.
- Balení, podepisování, aktualizace a distribuce aplikace.

Každé zásadní technické rozhodnutí bude projednáno a evidováno v ADR.

## 10. Stav dokumentu

DRAFT 0.1. Dokument čeká na společné technické projednání a schválení. Změny české verze musí být synchronizovány s odpovídající anglickou verzí.

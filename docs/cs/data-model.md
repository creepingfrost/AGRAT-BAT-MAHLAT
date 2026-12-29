# AGRAT – Datový model

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Data: Hybrid model" src="https://img.shields.io/badge/Data-Hybrid_model-2563eb?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Evidence](evidence-management.md) · [Korelace](correlation-engine.md) · [🇬🇧 English](../en/data-model.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---

**Verze:** 0.1  
**Stav:** DRAFT – logický datový model  
**Autoritativní rozhodnutí:** ADR-004 a ADR-005

## 1. Účel a hranice

Tento dokument popisuje logické datové oblasti AGRAT a vztahy mezi nimi. Nenahrazuje ADR-005 a neschvaluje konečné databázové schéma. SQLite zůstává jediným primárním datovým kontejnerem případu; binární důkazní obsah je ukládán jako BLOB podle ADR-004.

## 2. Základní principy

- původní důkazní obsah je oddělen od normalizovaných a analyticky odvozených dat;
- stabilní externí UUID slouží pro reference a výměnu, interní INTEGER ID pro lokální relační vazby;
- relační entity zůstávají autoritativními záznamy;
- události používají společné relační atributy a verzované JSON atributy specifické pro typ události;
- grafová vrstva reprezentuje vztahy nad existujícími záznamy, nikoli druhou databázi;
- každá odvozená hodnota a analytický vztah má provenienci;
- neznámé, chybějící a nedostupné hodnoty se nesmějí zaměňovat za nulové nebo negativní zjištění.

## 3. Logické datové oblasti

| Oblast | Účel | Příklady záznamů |
|---|---|---|
| Case Management | identita a rozsah případu | případ, stav, oprávnění |
| Entities | stabilní doménové objekty | osoba, zařízení, účet, lokalita |
| Sources & Acquisition | původ a získání dat | zdroj, adaptér, akviziční běh |
| Evidence | důkazní obsah a jeho životní cyklus | originál, pracovní kopie, manifest |
| Events | časově ukotvená pozorování | systémová událost, hovorové metadata |
| Intelligence | normalizace a analytické výstupy | artefakt, IOC shoda, nález |
| Correlation Graph | typované vztahy | uzel, hrana, odvozená vazba |
| Audit & Reporting | historie operací a výstupy | auditní událost, report |

Jde o logické oblasti, nikoli o schválený seznam tabulek.

## 4. Identifikace záznamů

Zvolený hybridní směr používá interní celočíselný primární klíč SQLite a stabilní externí UUID. Interní ID je optimalizováno pro lokální vazby a indexy; nesmí být používáno jako trvalý identifikátor při exportu nebo mezi databázemi.

UUID vzniká při vytvoření záznamu, zůstává stabilní a jeho unikátnost vynucuje databáze. Import zachovává UUID. Kolize musí být řešena bezpečně a explicitně; systém nesmí automaticky přepisovat existující záznam.

## 5. Události a atributy

Zvolený hybridní přístup odděluje:
- společné povinné vlastnosti události v relačních sloupcích;
- specifické atributy typu události ve verzovaném JSON dokumentu;
- často dotazované atributy, které lze později materializovat do indexovaných sloupců nebo pomocných relačních struktur.

JSON atributy musí být validovány podle verzovaného schématu typu události. Původní extrahovaná hodnota a normalizovaná hodnota musí být rozlišitelné a dohledatelné ke zdroji. Změna schématu nesmí zpětně změnit význam historických záznamů.

## 6. Grafová vrstva

Grafová vrstva je logickou projekcí nad relačními entitami a událostmi. Uzly odkazují na existující záznamy přes UUID. Hrany jsou typované a mohou nést časovou platnost, směr, zdroj, metodu odvození, stav ověření a odkaz na důkazní podklad.

Každá analyticky vytvořená hrana musí mít provenienci. Graf nesmí duplikovat BLOB obsah ani nahrazovat relační integritu. Přesná klasifikace nejistých vztahů zůstává předmětem otevřené části ADR-005.

## 7. Provenience a odvozená data

Každý analytický výstup musí umožnit dohledat vstupní důkazy, akviziční běhy, parser a jeho verzi, schéma výstupu, pravidla a jejich verzi, čas zpracování a známá omezení. Opakované zpracování nesmí přepsat starší výsledek; vytvoří novou odvozenou verzi.

## 8. Integrita a konzistence

Databázové transakce musí zachovat konzistenci metadat a BLOB obsahu. Neúplný ingest nesmí být prezentován jako dokončený důkaz. Cizí klíče, unikátnost UUID a validační pravidla musí být vynucena na datové vrstvě, nikoli pouze v GUI.

## 9. Otevřená rozhodnutí

Konečné schéma tabulek a vazeb, migrace, indexy, retenční pravidla, JSON schémata, deduplikace, limity BLOB, klasifikace nejistoty, šifrování a správa klíčů zůstávají otevřené. Závazné volby se zapisují do ADR a následně synchronizují do tohoto dokumentu.

## 10. Stav

DRAFT 0.1. Dokument shrnuje zvolené směry datového modelu, ale ADR-005 zůstává PROPOSED a konečné schéma není schváleno.


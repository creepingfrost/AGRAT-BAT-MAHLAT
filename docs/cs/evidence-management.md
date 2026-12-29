# AGRAT – Správa důkazů
<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/evidence-management.md)</p>

<p align="center"><b>Architektonická rozhodnutí:</b> [ADR-001](decisions/ADR-001-platform-strategy.md) · [ADR-002](decisions/ADR-002-deployment-model.md) · [ADR-003](decisions/ADR-003-technology-foundation.md) · [ADR-004](decisions/ADR-004-evidence-storage.md) · [ADR-005](decisions/ADR-005-data-model.md)</p>

---


**Verze:** 0.1  
**Stav:** DRAFT – logický návrh  
**Schválené rozhodnutí:** ADR-004 – ukládání BLOB v SQLite  
**Související:** ADR-002, ADR-003, ADR-005; R-001 až R-004

## 1. Účel

Evidence Management spravuje přijetí, integritu, provenienci, pracovní kopie, auditní historii a řízené zpřístupnění důkazních dat. Základní pravidlo: originál musí zůstat oddělený od všech následných analytických transformací.

## 2. Schválený model uložení

Podle ADR-004 je SQLite jediným primárním datovým kontejnerem případu. Strukturovaná metadata i binární obsah důkazních souborů jsou ukládány v databázi; originální obsah je uložen jako BLOB. Tento dokument nezavádí paralelní primární souborové úložiště.

Důsledky:
- databáze může být velmi objemná a operace musí počítat s velikostí BLOB;
- velké objekty musí být čteny a zapisovány streamovaně nebo inkrementálně;
- ingest metadat a BLOB musí být koordinován tak, aby nevznikl zdánlivě kompletní důkaz bez úplného obsahu;
- zálohování, obnova, export, kontrola integrity a údržba pracují s celým databázovým kontejnerem;
- WAL, checkpointing, limity souborového systému a souběžný přístup vyžadují samostatné ověření.

## 3. Životní cyklus důkazu

```mermaid
stateDiagram-v2
    [*] --> PendingIngest
    PendingIngest --> Ingesting
    Ingesting --> IntegrityVerified
    Ingesting --> Incomplete
    IntegrityVerified --> SealedOriginal
    SealedOriginal --> WorkingCopyCreated
    WorkingCopyCreated --> Analyzed
    Analyzed --> Reported
    Incomplete --> Quarantined
    SealedOriginal --> Exported
    Reported --> Exported
```

Stavy jsou koncepční a musí být upřesněny při návrhu schématu. Přechod do SealedOriginal je povolen až po dokončení zápisu a ověření integrity podle schváleného profilu. Přerušený ingest zůstává Incomplete a nesmí být prezentován jako validní originál.

## 4. Originál a odvozené objekty

| Objekt | Pravidlo |
|---|---|
| Originální důkaz | Po přijetí neměnný pro běžné analytické operace |
| Pracovní kopie | Samostatně evidovaná a propojená s originálem |
| Normalizovaná data | Odvozený výstup s verzí parseru a metodou |
| Analytický nález | Interpretace s proveniencí a stavem ověření |
| Report | Reprodukovatelný výstup s odkazy na podklady a limity |

Transformace nikdy nepřepisuje originál. Každá pracovní kopie a odvozený artefakt zaznamená zdroj, čas vytvoření, nástroj a verzi, parametry transformace a výsledek kontroly.

## 5. Ingest a integrita

Ingest musí být bezpečný vůči přerušení. Systém rozlišuje přijetí zdroje, zahájení zápisu, dokončení zápisu, kontrolu integrity a finální uzavření důkazu. Selhání kteréhokoli kroku musí být zaznamenáno a nesmí vytvořit falešný stav dokončení.

Konkrétní hashovací algoritmus, pořadí výpočtu hashe, podpisy, šifrování a správa klíčů nejsou schváleny. Dokumentace nesmí předstírat, že konkrétní kryptografický profil již existuje.

## 6. Provenience a chain of custody

Každý důkazní záznam musí být dohledatelný k případu, zdrojovému zařízení nebo importu, akvizičnímu běhu a metodě, operátorovi nebo procesu, času a kontextu získání, kontrolám integrity a jejich výsledkům a všem pracovním kopiím, parserům, analytickým běhům a exportům, které z něj vycházejí.

Auditní historie musí být doplňovaná, nikoli tiše přepisovaná. Opravy metadat musí zachovat historii změny a původní hodnotu.

## 7. Export a sdílení

Export musí být explicitní, auditovaný a omezený na vybrané položky případu. Exportovaný balíček musí nést manifest, identifikátory, provenienci, integritní údaje podle schváleného profilu a popis omezení. Automatické odesílání důkazů na externí služby je zakázáno. Přesný formát výměny zůstává otevřený.

## 8. Výkon, zálohování a obnova

Návrh musí později ověřit velikost databáze a chování při velkých BLOB, streamované čtení a zápis, paměťové limity, transakční hranice, obnovu po pádu, WAL a checkpointing, konzistenci záloh, ověřené obnovení a export velkých případů.

Konkrétní strategie a limity budou samostatně schváleny; tento dokument je nepředjímá.

## 9. Otevřená rozhodnutí

Hashovací algoritmus a profil, šifrování databáze, správa klíčů, schéma metadat, BLOB limity, SQLite pragmata, zálohování, obnova, retence a formát exportu.

## 10. Stav

DRAFT 0.1. Ukládání originálních důkazů jako BLOB v SQLite je schváleno v ADR-004; tato kapitola popisuje logický životní cyklus a dosud nevyřešené detaily.


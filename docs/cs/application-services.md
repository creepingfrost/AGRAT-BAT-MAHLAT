# AGRAT – Aplikační služby a interní kontrakty

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/application-services.md)</p>

---

**Verze:** 0.1 · **Stav:** DRAFT – logická specifikace · **Závislosti:** ADR-001 až ADR-005

## 1. Účel a rozsah

Dokument definuje logické hranice aplikačního jádra AGRAT a kontrakty mezi GUI, CLI, aplikačními službami, policy vrstvou, akvizičními adaptéry, analytickými moduly a úložištěm. Nevybírá konkrétní IPC protokol, síťový transport ani finální podobu Python balíčků. GUI a CLI jsou pouze vstupní adaptéry nad společným aplikačním jádrem.

## 2. Základní pravidla

- Prezentační vrstva nesmí obsahovat doménová pravidla, přímé SQL ani vlastní akviziční logiku.
- Každá operace prochází aplikační službou a příslušnou policy kontrolou.
- Služby přijímají validované vstupní DTO a vracejí verzované výstupní DTO.
- Doménové chyby jsou stabilní a nezávislé na GUI/CLI; prezentační vrstva je pouze převádí na srozumitelné zprávy.
- Dlouhé úlohy jsou identifikovatelné, přerušitelné tam, kde je to bezpečné, a jejich stav je auditovatelný.
- Transakční hranice odpovídají konzistentním změnám případu; externí operace se nesmí vydávat za součást SQLite transakce.

## 3. Logické vrstvy

| Vrstva | Odpovědnost | Zakázané zkratky |
|---|---|---|
| GUI / CLI | vstup, prezentace, interakce | SQL, přímé volání adaptéru |
| Application Services | use-cases, orchestrace, transakční koordinace | obcházení policy |
| Domain | entity, hodnotové objekty, invarianty | závislost na Qt nebo Typer |
| Policy Enforcement | autorizace, scope, capability a režim | implicitní povolení |
| Ports | abstraktní kontrakty pro DB, adaptéry, hodiny a soubory | skryté globální závislosti |
| Adapters | konkrétní implementace portů | samostatná doménová logika |
| Persistence | SQLite repository a transakce | přímý přístup z UI |

## 4. Typy operací

**Command** mění stav: vytvořit případ, zaregistrovat zdroj, zahájit akvizici, ingestovat důkaz, vytvořit pracovní kopii, spustit analýzu nebo exportovat report. Command musí mít jednoznačný účel, identifikátor požadavku, aktéra, kontext případu a autorizační kontext.

**Query** pouze čte: zobrazit případ, vyhledat důkazy, načíst časovou osu nebo prozkoumat graf. Query nesmí skrytě měnit data, spouštět akvizici ani vytvářet analytické nálezy.

**Job** reprezentuje dlouhotrvající operaci. Má stabilní ID, typ, stav, čas zahájení/ukončení, průběh, výsledek, omezení, chybu a vazbu na audit. Doporučené stavy: QUEUED, VALIDATING, RUNNING, PAUSED, COMPLETED, PARTIAL, FAILED, CANCELLED, REJECTED. Přechody musí být explicitní; PARTIAL není synonymem COMPLETED.

## 5. Minimální kontrakt požadavku

Každý command nese: `request_id`, `schema_version`, `actor_id`, `case_uuid` (pokud se vztahuje k případu), `issued_at`, `operation`, `parameters` a autorizační referenci. Čas a aktér se nesmí přijímat jako důvěryhodné jen proto, že je dodala UI vrstva; jádro je ověří nebo samo doplní z důvěryhodného kontextu.

Výsledek nese: `request_id`, `status`, `result`, `warnings`, `limitations`, `audit_reference` a případně `job_id`. Chybějící data se reprezentují explicitně, nikoli falešnou nulou nebo prázdným úspěchem.

## 6. Chyby a jejich klasifikace

| Kódová oblast | Význam | Příklad |
|---|---|---|
| VALIDATION | neplatný vstup | chybné UUID nebo nepodporované schéma |
| AUTHORIZATION | operace není povolena | chybějící oprávnění nebo scope |
| CAPABILITY | zařízení/metoda funkci neposkytuje | API není dostupné |
| CONFLICT | stav se mezitím změnil | důkaz již uzavřen |
| INTEGRITY | porušení integrity | nesoulad kontrolního součtu |
| STORAGE | chyba SQLite nebo nedostatek místa | transakce nebyla potvrzena |
| ADAPTER | selhání platformního adaptéru | přerušení komunikace |
| ANALYSIS | selhání parseru/pravidla | nepodporovaný artefakt |
| INTERNAL | neočekávaná chyba | neklasifikovaná výjimka |

Chybová zpráva nesmí obsahovat tajemství, citlivý obsah důkazu ani interní stack trace určený běžnému operátorovi. Detail patří do chráněného diagnostického záznamu s redakcí.

## 7. Transakce, opakování a idempotence

- Každý command definujte jako idempotentní, nebo výslovně ne-idempotentní.
- Opakování požadavku nesmí vytvořit duplicitní ingest nebo dvojí spuštění nebezpečné operace.
- Používejte idempotency key navázaný na operaci a případ; jeho rozsah a retence budou součástí schématu.
- SQLite transakce chrání lokální změny. Operace na zařízení, externím médiu nebo exportu vyžadují vlastní stavový automat a kompenzační postup; nelze je atomicky zahrnout do databázové transakce.
- Při pádu procesu musí být možné rozlišit nedokončenou operaci od úspěšně dokončené.

## 8. Verzování kontraktů

Každý veřejný interní kontrakt má verzi schématu. Změny kompatibilní se zpětnou kompatibilitou mohou zvýšit minor verzi; odstranění nebo změna významu pole vyžaduje major verzi a migrační plán. Neznámá major verze se odmítne bezpečně. JSON atributy událostí se řídí verzovanými schématy ADR-005.

## 9. Otevřená rozhodnutí

Samostatné ADR musí určit: zda jsou GUI/CLI ve stejném procesu, nebo komunikují přes lokální IPC; konkrétní serializaci; model souběžnosti a fronty úloh; API compatibility policy; a přesný model přerušení/obnovy úloh. Do té doby jsou výše uvedené kontrakty logickým návrhem, nikoli implementačním API.

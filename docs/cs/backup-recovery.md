# AGRAT – Zálohování a obnova

<p align="center"><img src="../assets/h5n1-research-mark.svg" alt="H5N1 Research" width="172"></p>

<p align="center"><img alt="AGRAT: BAT MAHLAT" src="https://img.shields.io/badge/AGRAT-BAT_MAHLAT-172554?style=flat-square"> <img alt="Document: Draft" src="https://img.shields.io/badge/Document-Draft-d97706?style=flat-square"> <img alt="Docs: CS + EN" src="https://img.shields.io/badge/Docs-CS_%2B_EN-2563eb?style=flat-square"> <img alt="Core: Python 3.13+" src="https://img.shields.io/badge/Core-Python_3.13%2B-3776ab?style=flat-square"> <img alt="Database: SQLite" src="https://img.shields.io/badge/Database-SQLite-003b57?style=flat-square"></p>

<p align="center">[← Domů](../../README.md) · [Architektura](architecture.md) · [Bezpečnost](security.md) · [🇬🇧 English](../en/backup-recovery.md)</p>

---

**Verze:** 0.1 · **Stav:** DRAFT – provozní specifikace · **Závislosti:** ADR-002, ADR-004

## 1. Účel

Definovat bezpečný návrh záloh a obnovy pro lokální SQLite databázi, která obsahuje metadata i důkazní BLOB. Záloha musí zachovat transakční konzistenci, integritu důkazů, audit a vazby mezi záznamy.

## 2. Základní zásady

- Záloha je lokální nebo na explicitně schváleném offline médiu; automatický upload do cloudu je zakázán.
- Kopie databázového souboru za běhu bez koordinace SQLite není přijatelný postup.
- Záloha musí zahrnovat konzistentní stav databáze včetně obsahu BLOB a metadat.
- Záloha a obnova jsou auditované operace.
- Záloha není ověřená, dokud neproběhne kontrola integrity a test obnovy.
- Záložní médium musí být chráněno proti neoprávněnému čtení, změně a ztrátě.

## 3. Zálohovací tok

1. Ověřit oprávnění operátora, stav případu a dostupné místo.
2. Zjistit stav SQLite, včetně WAL a aktivních transakcí.
3. Použít SQLite mechanismus pro konzistentní zálohu; prosté kopírování živého databázového souboru je zakázáno.
4. Zapsat zálohu do dočasného cíle, dokončit flush a ověřit čitelnost.
5. Vytvořit manifest: ID zálohy, zdrojový kontejner, čas, verze AGRAT, schéma DB, velikost, kryptografický profil a stav ověření.
6. Ověřit databázovou konzistenci a integritu důkazních objektů.
7. Atomicky dokončit publikaci zálohy a zapsat auditní událost.
8. Neúspěšná nebo přerušená záloha zůstává označena jako neúplná a nesmí nahradit poslední validní zálohu.

## 4. Obnova

Obnova probíhá do nového cílového umístění, nikoli přepsáním jediné dostupné kopie. Před zpřístupněním:
- ověřit manifest, původ a integritu záložního artefaktu;
- ověřit podporovanou verzi schématu a dostupnost potřebných klíčů;
- provést SQLite integrity check a aplikační kontroly referenční integrity;
- ověřit důkazní digesty a vazby originál/pracovní kopie;
- spustit migrace pouze na pracovní kopii obnovy a zachovat původní záložní artefakt;
- zaznamenat výsledek a případné limity.

Pokud ověření selže, obnova se označí jako FAILED/QUARANTINED a databáze se nepředstaví jako validní případ.

## 5. WAL a provozní konzistence

WAL, checkpointing, journal mode, souběžné čtení/zápis a bezpečné vypnutí musí být ověřeny v samostatných testech. Zálohovací procedura musí používat podporované SQLite API a respektovat aktivní transakce. Konkrétní pragmata a checkpoint policy zůstávají otevřené.

## 6. Retence a ochrana médií

Retenční doby, počet kopií, rotace médií, fyzické uložení a postup likvidace musí být definovány provozní politikou. Mazání záloh nesmí být automaticky odvozováno od smazání případu. Média obsahující důkazy musí být šifrována podle dosud neschváleného kryptografického profilu a přístup k nim auditován.

## 7. Cíle obnovy

RPO a RTO zatím nejsou stanoveny. Jejich hodnoty závisejí na objemu BLOB, kapacitě lokálního úložiště, četnosti záloh a požadavcích provozovatele. Musí být vybrány před produkčním nasazením a ověřeny měřením, nikoli odhadem.

## 8. Akceptační podmínky

- Záloha během aktivního provozu je konzistentní a obnovitelná.
- Přerušená záloha nikdy nenahradí poslední validní zálohu.
- Obnova probíhá do odděleného cíle.
- Obnovený případ projde databázovou, referenční a důkazní kontrolou.
- Ztráta klíče, chybějící WAL nebo poškozený BLOB vyvolá explicitní chybu.
- Test obnovy je opakovatelný a auditovaný.

## 9. Otevřená rozhodnutí

ADR musí určit zálohovací strategii, RPO/RTO, retenci, podporované offline médium, šifrování a správu klíčů, export/archivaci a postup bezpečného mazání.

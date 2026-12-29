# Interní vývojové poznámky AGRAT

**Datum aktualizace:** 29. 12. 2026  
**Stav produktu:** FOUNDATION  
**Primární větev implementace:** `main`  
**Větev technické dokumentace:** `docs/foundation-draft`  
**Jazyk:** česká primární verze; anglická verze je obsahově rovnocenná.

> Tento dokument je interní technický záznam vývoje. Není uživatelským návodem ani tvrzením, že cílové moduly jsou již implementovány.

## 1. Účel a produktový směr

AGRAT – BAT MAHLAT je navrhována jako civilní, transparentní a lokálně provozovaná platforma pro mobilní intelligence, digitální forenziku a bezpečnostní výzkum. Inspirací je šíře mobilní intelligence, nikoli tajné kompromitování zařízení nebo spyware chování.

Základní produktové principy:

- získat maximum bezpečnostně relevantních informací, které lze oprávněně získat;
- rozlišovat skutečně dostupná data od odhadů a nedostupných údajů;
- hledat známky kompromitace, malwaru, spyware a chybných konfigurací;
- zachovat provenienci, integritu a reprodukovatelnost analytických závěrů;
- vysvětlit, z čeho nález vychází a s jakou jistotou;
- provozovat běžné pracovní postupy lokálně, bez povinného cloudu;
- aktivní výzkum zranitelností oddělit od běžného vyšetřovacího workflow.

Identifikátor IMEI/TAC je vstupem pro identifikaci a korelaci dostupných dat. Není síťovou adresou ani oprávněním k přístupu do zařízení. AGRAT nesmí předstírat, že z pouhého IMEI dokáže číst interní data telefonu.

## 2. Schválené architektonické volby

### ADR-001 – cílové platformy

- Android a iOS jako mobilní cílové platformy.
- Windows jako desktopová platforma.
- Desktopové GUI a CLI sdílejí aplikační a analytické jádro.
- Dokumenty: `docs/cs/decisions/ADR-001-platform-strategy.md` a anglický ekvivalent.

### ADR-002 – provozní model

- Plně lokální provoz jako výchozí režim.
- Případy, důkazy, analýza, korelace a reporty zůstávají pod kontrolou provozovatele.
- Žádné automatické odesílání důkazů ani dat případů.
- Volitelné síťové obohacení nesmí být podmínkou základního workflow.
- Dokumenty: `ADR-002-deployment-model.md` v CS/EN.

### ADR-003 – technologický základ

| Oblast | Schválená technologie |
|---|---|
| Hlavní jazyk | Python 3.13+ |
| Windows GUI | PySide6 / Qt |
| CLI | Typer + Rich |
| Lokální databáze | SQLite |
| Validace | Pydantic |
| Kryptografické operace | Cryptography |
| Android adapter | Kotlin pouze pro nutná nativní API |
| iOS adapter | Swift pouze pro nutná nativní API |

Python zůstává hlavním jazykem aplikačního a analytického jádra. GUI ani CLI nesmějí obsahovat duplicitní implementace analytické logiky.

### ADR-004 – ukládání důkazů

Byla vybrána varianta C: metadata i binární důkazní obsah jako BLOB přímo v SQLite. Originál musí zůstat logicky oddělený od pracovních kopií. Konkrétní hashovací algoritmus, šifrování, správa klíčů, schéma a backup/recovery zůstávají samostatnými rozhodnutími.

### ADR-005 – datový model

ADR-005 je stále PROPOSED. Zaznamenané koncepční směry zahrnují hybridní relační/JSON atributy, interní integer ID + externí UUID, graf nad existujícími entitami, víceúrovňové hodnocení vztahů, evidenci podpůrných i rozporných zdrojů a neměnné revize analytických závěrů. Automatika nesmí sama potvrdit závěr jako CONFIRMED.

## 3. Bezpečnostní hranice

Schválené principy:

- R-001 Zero-Root Forensics.
- R-002 Least Privilege Acquisition.
- R-003 Capability Detection.
- R-004 Automated Device Security Assessment se stavy PASS, FAIL, UNKNOWN a NOT ACCESSIBLE.
- R-005 Vulnerability Intelligence & Defensive Research.
- R-006 Controlled Vulnerability Research & Authorized Testing.

Aktivní exploit PoC a aktivní testování jsou povoleny pouze v autorizované izolované laboratoři. Běžný vyšetřovací režim nesmí spouštět exploit proti vyšetřovanému zařízení. Neznámý stav autorizace znamená zamítnutí chráněné operace. Nedostupná data nikdy neznamenají PASS.

## 4. Historie implementace a důvody

### 4.1 Základ Python balíčku

Projekt používá `src/` layout a balíček `agrat`. Verze je `0.1.0.dev0`. Základní aplikační služba `get_runtime_status()` vrací neměnný Pydantic model `RuntimeStatus`.

Runtime status zatím uvádí:
- fázi FOUNDATION;
- aplikační implementaci jako nepřipravenou;
- správu případů jako nedostupnou;
- akvizici důkazů jako nedostupnou.

Tento stav je záměrný: UI a CLI mají zobrazovat skutečný stav, nikoli produktovou vizi jako hotovou funkci. Služba nemá vedlejší účinky a nepřistupuje k zařízení ani k datům případu.

### 4.2 Identifikátory

V `src/agrat/domain/identifiers.py` jsou definovány typy `CaseUUID`, `RecordUUID` a `InternalRecordId` jako NewType. Parsery ověřují syntaktickou platnost UUID a záměrně nevybírají UUID verzi. Volba generování a verze UUID je oddělená od parsování a vyžaduje samostatné rozhodnutí.

### 4.3 CLI

Typer CLI obsahuje příkazy:
- `agrat status` – zobrazení aktuálních schopností;
- `agrat version` – verze balíčku.

CLI je tenká prezentační vrstva nad aplikační službou. Neprovádí akvizici, přístup k zařízení ani práci s případy.

### 4.4 První desktopové GUI

Dne 29. 12. 2026 byl přidán první nativní shell PySide6:
- `src/agrat/desktop.py`;
- `src/agrat/resources/agrat-icon.svg`;
- `tests/test_desktop.py`;
- entry point `agrat-gui = agrat.desktop:main`.

Rozhraní zobrazuje identitu AGRAT, verzi, fázi a skutečné capability flags z `RuntimeStatus`. Jediná akce je kopírování diagnostického stavu do systémové schránky. Nebyla přidána tlačítka pro neimplementované funkce.

Vzhled používá tmavý základ, ocelovou typografii a střídmé modré/červené akcenty navazující na schválenou identitu. Ikona je součástí Python package resources, aby nebyla závislá na pracovním adresáři.

### 4.5 Testovací základ

CI kontroluje:
1. Ruff formátování;
2. Ruff lint;
3. mypy strict nad `src`;
4. pip-audit nad nainstalovanými závislostmi;
5. pytest s coverage minimum 80 %.

GUI testy používají `QT_QPA_PLATFORM=offscreen`, takže lze ověřit Qt widgety v headless CI. Testy kontrolují titulek, runtime verzi, minimální rozměr, dostupnost ikony, obsah schránky a přítomnost ikony jako package resource.

### 4.6 Zpevnění závislostí a CI

Audit ukázal, že metabalíček `PySide6` stahoval také moduly, které aktuální shell nepoužívá, zejména WebEngine a PDF. Závislost byla změněna na `PySide6-Essentials`, která poskytuje potřebné základní Qt moduly a zmenšuje zbytečný balíčkový rozsah.

GitHub Actions byly připnuty na konkrétní commit SHA:
- `actions/checkout`: `fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09` (v5);
- `actions/setup-python`: `ece7cb06caefa5fff74198d8649806c4678c61a1` (v6).

Do vývojových závislostí byl přidán `pip-audit`. Byl přidán Dependabot pro týdenní aktualizace Python závislostí a GitHub Actions.

Důvod: omezení zbytečných komponent, omezení rizika změny obsahu tagu GitHub Action a pravidelná kontrola známých zranitelností závislostí.

## 5. Bezpečnostní audit – shrnutí

Podrobný report: [Bezpečnostní audit FOUNDATION 2026-12-29](security-audits/2026-12-29-foundation-audit.md).

Audit zahrnoval statickou kontrolu aktuálního Python kódu, testů, `pyproject.toml`, requirements souborů, GitHub Actions, .gitignore a návrhových bezpečnostních dokumentů.

Nálezy:
- AUD-001 – mypy odhalil typovou chybu při inicializaci QApplication; opraveno přímou konstrukcí QApplication.
- AUD-002 – zbytečně široký PySide6 metabalíček; nahrazen PySide6-Essentials.
- AUD-003 – GitHub Actions používaly pohyblivé tagy; připnuto na ověřené commit SHA.
- AUD-004 – CI nemělo automatický audit Python závislostí; přidán pip-audit.
- AUD-005 – chybí zveřejněný bezpečnostní disclosure postup; zůstává otevřeno.
- AUD-006 – chybí lockfile/hash-locked reprodukovatelná instalace; zůstává otevřeno.
- AUD-007 – SBOM, podpisy a attestation release artefaktů nejsou zavedeny; odložit do fáze distribuce.
- AUD-008 – cílové bezpečnostní mechanismy akvizice, autorizace a evidence zatím nejsou implementovány; současný build nemá tyto schopnosti a runtime to explicitně přiznává.

Žádný potvrzený vzdáleně zneužitelný aplikační exploit nebyl v současném minimálním základu identifikován. To není certifikace bezpečnosti celé cílové platformy.

## 6. Git workflow a ochrana uživatelských změn

Používají se pouze dvě existující větve:
- `main` pro aplikaci a veřejné README;
- `docs/foundation-draft` pro technickou dokumentaci.

Před zápisem se načítá HEAD a SHA souborů. Změny se publikují přes očekávaný SHA a fast-forward update. Při nesouladu HEAD se operace zastaví. Veřejná README nesmí obsahovat interní vývojářské návody; tyto poznámky patří pouze do dokumentační větve.

## 7. Stav ověření

Commit `fd4b1e21dd6bbe5de09e321364ae500e7b0ce349` přinesl opravu QApplication, PySide6-Essentials, připnutí Actions a pip-audit. Commit `5b20f7154db6c8db00826a974222c46cd52a51b4` přidal Dependabot a test package ikony. Následně byl upraven formát testu. CI následně odhalilo zranitelnost pytest 8.4.2 a chybějící systémovou knihovnu EGL v headless Ubuntu. Commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c` zvýšil minimální verzi pytest na 9.0.3, aktualizoval rozsahy pytest-cov/mypy/Rich, přidal Qt runtime knihovny a přeskočil vlastní editable balíček v pip-audit.

Aktuální implementační HEAD při poslední aktualizaci poznámek: `dceefbdd38b097a2bcd602d792a7d895c2f0a255`. Předchozí CI run `52577370385` pro předchozí commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c`: SUCCESS; 22 tests passed; 93.37 % coverage; pip-audit reported no known vulnerabilities. Nové ověřené Actions v7 jsou v samostatném CI běhu a jeho výsledek je nutné zkontrolovat.

CI pro commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c` úspěšně doběhlo (run `52577370385`). Prošly Ruff format, Ruff lint, mypy, pip-audit i pytest. Bylo spuštěno 22 testů; coverage dosáhlo 93,37 % (požadavek 80 %). pip-audit v tomto běhu nenašel známé zranitelnosti. Instalace Qt runtime knihoven a headless GUI testy také prošly. GUI však nebylo vizuálně ověřeno na Windows.

## 8. Další doporučené kroky

1. Dokončit CI pro nejnovější HEAD a řešit pouze chyby doložené logem.
2. Ověřit GUI na Windows, včetně škálování, fontů, SVG ikony a clipboardu.
3. Připravit lockfile a reprodukovatelný build bez automatického přechodu na neověřené verze.
4. Zřídit soukromý kanál pro hlášení zranitelností a přidat bezpečnostní disclosure policy.
5. Navrhnout threat model pro lokální desktopovou stanici, případová data, importované artefakty a parsery.
6. Implementovat Policy Enforcement Core dříve než jakoukoli akviziční schopnost.
7. Navrhnout integritu důkazů, hashování, audit a obnovu v samostatných rozhodnutích.
8. Teprve po ověřeném GUI řešit EXE, installer, podpisy, SBOM a aktualizace.

## 9. Co tento záznam netvrdí

- že AGRAT už analyzuje Android nebo iOS;
- že umí získávat data podle IMEI;
- že už existuje case storage nebo evidence acquisition;
- že je hotový installer nebo EXE;
- že CI pro poslední commit již prošlo;
- že audit prokázal bezpečnost budoucích, dosud neimplementovaných modulů.

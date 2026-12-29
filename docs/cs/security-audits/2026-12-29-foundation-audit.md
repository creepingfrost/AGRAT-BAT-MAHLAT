# Bezpečnostní audit AGRAT – FOUNDATION

**ID auditu:** AGRAT-AUDIT-2026-12-29-01  
**Datum:** 29. 12. 2026  
**Rozsah:** aktuální implementační základ na větvi `main`  
**Typ:** interní bezpečnostní review ve stylu bug bounty  
**Metoda:** statická kontrola zdrojového kódu, konfigurace, testů a CI; kontrola návrhového bezpečnostního modelu  
**Stav:** CI pro commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c` úspěšné; pět technických nálezů opraveno nebo mitigováno a ověřeno, čtyři procesní/architektonické body zůstávají otevřené nebo odložené.

## 1. Shrnutí

Audit se zaměřil na skutečně existující implementaci, nikoli na budoucí produktovou vizi. Aktuální aplikace je malý základ: runtime status, CLI, parser UUID a první PySide6 desktop shell. Neobsahuje akvizici mobilních dat, práci s případy, síťové skenování, vzdálené spojení, parser importovaných důkazů ani laboratorní executor.

V aktuálním rozsahu nebyla potvrzena vzdáleně zneužitelná aplikační zranitelnost. Byly však nalezeny problémy kvality a supply-chain hardeningu, které mají bezpečnostní dopad na budoucí distribuci a údržbu. Čtyři nálezy byly opraveny nebo mitigovány v kódu/CI; tři zůstávají jako otevřené procesní nebo distribuční úkoly. Jeden nález popisuje hranici současné implementace.

**Důležité:** „Nebylo nalezeno“ neznamená „neexistuje“. Tento audit nepředstavuje penetrační test hotového produktu ani bezpečnostní certifikaci.

## 2. Rozsah a metoda

### Zkontrolované části

- `src/agrat/application.py`
- `src/agrat/cli.py`
- `src/agrat/desktop.py`
- `src/agrat/domain/identifiers.py`
- `src/agrat/resources/agrat-icon.svg`
- testy aplikační vrstvy, CLI, identifikátorů a desktopu
- `pyproject.toml`, `requirements.txt`, `requirements-dev.txt`
- `.github/workflows/quality.yml`
- `.github/dependabot.yml`
- `.gitignore`
- návrhové dokumenty architektury a bezpečnostního modelu
- schválená ADR-001 až ADR-004 a návrhová ADR-005

### Kontrolní oblasti

- vstupy a validace;
- práce s identifikátory;
- vedlejší účinky a přístup k zařízení;
- UI a systémová schránka;
- závislosti a zbytečná komponentová plocha;
- GitHub Actions supply chain;
- automatizované testy a dependency audit;
- soulad implementace s deklarovanými bezpečnostními hranicemi;
- rozdíl mezi cílovou architekturou a skutečně implementovanými kontrolami.

### Omezení

- nebyl proveden dynamický penetrační test Windows stanice;
- nebyl proveden fuzzing parserů, protože zatím neexistují forenzní parsery;
- nebyla testována akvizice Android/iOS, protože není implementována;
- nebyla provedena analýza runtime chování na fyzickém zařízení;
- nebyl ověřen podpis nebo distribuce EXE, protože release balíček neexistuje;
- CI run `52577370385` pro commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c` skončilo SUCCESS. Ruff format, Ruff lint, mypy, pip-audit i pytest prošly. Bylo spuštěno 22 testů s coverage 93,37 %. pip-audit nenašel známé zranitelnosti. Tím je ověřena oprava pytest a systémových Qt knihoven pro tento CI runner. Následně byly Actions aktualizovány na ověřené v7 SHA; CI pro nový commit `dceefbdd38b097a2bcd602d792a7d895c2f0a255` je nutné ověřit zvlášť. Windows GUI runtime stále čeká na samostatné vizuální ověření.

## 3. Nálezy

### AUD-001 – Typová chyba při inicializaci QApplication

**Závažnost:** LOW  
**Kategorie:** build integrity / correctness  
**Stav:** OPRAVENO, čeká na potvrzení finálního CI běhu.

**Popis**

V `src/agrat/desktop.py` se používalo:

```python
app = QApplication.instance() or QApplication(sys.argv)
```

Typová definice PySide6 vrací z `QApplication.instance()` typ `QCoreApplication | None`. Následné volání `setStyle()` a `setFont()` proto neprošlo strict mypy kontrolou.

**Dopad**

CI končila před spuštěním pytest. Nový desktop shell tak neměl kompletní automatickou kontrolu. Nešlo o potvrzenou možnost vzdáleného zneužití, ale o blokující chybu kvality a ověřitelnosti.

**Oprava**

Použita přímá konstrukce `QApplication(sys.argv)`, která odpovídá entry pointu samostatného desktop procesu a dává statické typové kontrole správný typ.

**Proč je to důležité**

Typová kontrola je součástí obrany proti regresím. Chyba v CI nesmí být maskována vypnutím mypy nebo ignorováním řádků.

### AUD-002 – Nadměrná komponentová plocha závislosti Qt

**Závažnost:** LOW  
**Kategorie:** attack surface / dependency minimization  
**Stav:** OPRAVENO, čeká na potvrzení finálního CI běhu.

**Popis**

Závislost `PySide6` instalovala vedle základních modulů také další balíčky, mimo jiné Qt WebEngine a PDF moduly. Současný shell používá pouze základní Qt Widgets, Core a Gui.

**Dopad**

Nepoužívané komponenty zvyšují velikost distribuce, počet závislostí, množství kódu, které musí být udržováno, a potenciální plochu budoucího útoku. Přítomnost WebEngine by byla obzvlášť nežádoucí, pokud ji aplikace vůbec nepotřebuje.

**Oprava**

Závislost byla změněna na `PySide6-Essentials>=6.8,<7`. Tato volba odpovídá současnému rozsahu GUI. Pokud budoucí modul bude potřebovat další Qt komponentu, musí být přidána explicitně a s odůvodněním.

**Proč je to důležité**

Princip least functionality: nedodávat komponenty, které aplikace nepotřebuje.

### AUD-003 – GitHub Actions připnuté pouze na pohyblivé tagy

**Závažnost:** MEDIUM  
**Kategorie:** CI/CD supply chain  
**Stav:** OPRAVENO.

**Popis**

Workflow používal `actions/checkout@v4` a `actions/setup-python@v5`. Tag je pohyblivý reference pointer a nemusí navždy ukazovat na stejný commit.

**Dopad**

Změna cíle tagu nebo kompromitace upstream repozitáře může změnit kód vykonávaný v CI bez změny našeho workflow souboru. I při read-only GITHUB_TOKEN může kompromitovaná akce ovlivnit důvěryhodnost build/test výsledků a přístup k běhovému prostředí.

**Oprava**

Akce jsou připnuty na ověřené commit SHA:

- checkout v7.0.1: `3d3c42e5aac5ba805825da76410c181273ba90b1`;
- setup-python v7.1.0: `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`.

Oba commity pocházejí z oficiálních upstream tagů a GitHub u nich uvádí ověřený podpis. Obě akce používají Node 24.

Komentář uvádí odpovídající verzi. Při aktualizaci musí být ověřeno, že SHA patří oficiálnímu upstream repozitáři a očekávanému tagu.

**Proč je to důležité**

CI je součástí softwarového dodavatelského řetězce. Pinning omezuje možnost tiché změny spouštěného kódu.

### AUD-004 – Chybějící automatický audit Python závislostí

**Závažnost:** MEDIUM  
**Kategorie:** dependency vulnerability management  
**Stav:** MITIGOVÁNO; ověřit výsledek aktuálního pip-audit běhu.

**Popis**

Původní CI prováděla formátování, lint, typovou kontrolu a testy, ale nekontrolovala instalované závislosti proti známým zranitelnostem. Po přidání `pip-audit` byl v instalovaném testovacím prostředí zjištěn `pytest 8.4.2`, který je zasažen advisorem `PYSEC-2026-1845` / `CVE-2025-71176` / `GHSA-6w46-j5rx-g56g`. Zranitelnost se týká práce s dočasnými adresáři `/tmp/pytest-of-{user}` na Unixu a může umožnit lokální DoS nebo potenciální zvýšení oprávnění. Opravená verze je `9.0.3`. Viz [OSV advisory](https://osv.dev/vulnerability/PYSEC-2026-1845).

**Dopad**

Známá zranitelnost přímé nebo tranzitivní závislosti mohla zůstat bez automatického upozornění. To je zvlášť důležité u forenzního softwaru, který bude v budoucnu parsovat nedůvěryhodné soubory.

**Oprava**

- přidán `pip-audit>=2.7,<3` do dev závislostí;
- CI spouští `pip-audit --skip-editable`;
- pytest minimum zvýšeno na `9.0.3`, protože verze do 9.0.2 jsou zasaženy CVE-2025-71176;
- pytest-cov minimum zvýšeno na 7 a rozsah rozšířen do 8;
- Dependabot kontroluje týdenní aktualizace Python balíčků.

**Omezení mitigace**

pip-audit porovnává známé advisories s nainstalovanými verzemi. Neprokazuje absenci zero-day zranitelností, škodlivého balíčku, kompromitovaného maintainer účtu ani chyb v našem kódu.

### AUD-009 – Chybějící systémové EGL knihovny v headless CI

**Závažnost:** LOW / build environment  
**Kategorie:** test environment reliability  
**Stav:** OPRAVENO A OVĚŘENO CI.

**Popis**

Po přechodu GUI testů na PySide6-Essentials se pytest kolekce v Ubuntu runneru zastavila na `ImportError: libEGL.so.1: cannot open shared object file`. Nastavení `QT_QPA_PLATFORM=offscreen` samo o sobě nezajišťuje instalaci systémových dynamických knihoven Qt.

**Dopad**

GUI testy se vůbec nespustily, takže CI neposkytovalo žádný důkaz o jejich funkčnosti.

**Oprava**

Workflow nyní před instalací Python balíčků doinstaluje `libegl1`, `libgl1` a `libxkbcommon0`. Je nutné potvrdit, že instalace i následné Qt testy projdou na runneru.

### AUD-005 – Chybí veřejný postup pro bezpečnostní hlášení

**Závažnost:** LOW / procesní  
**Kategorie:** vulnerability disclosure  
**Stav:** OTEVŘENO.

**Popis**

V repozitáři nebyl nalezen samostatný `SECURITY.md` s podporovanými verzemi, bezpečným kanálem pro hlášení, očekávanou dobou reakce a pravidly koordinovaného zveřejnění.

**Dopad**

Výzkumník nemusí mít jasnou cestu, jak citlivý nález bezpečně nahlásit. Veřejné issue může nechtěně zveřejnit reprodukční detaily dříve, než je dostupná oprava.

**Doporučená oprava**

1. Ověřit a případně zapnout GitHub Private Vulnerability Reporting.
2. Přidat `SECURITY.md` s podporovanými verzemi a postupem hlášení.
3. Definovat potvrzení přijetí, triage, koordinaci opravy a disclosure.
4. Neuvádět neověřenou e-mailovou adresu ani slibovanou SLA bez skutečné podpory.

**Proč není označeno jako opravené**

V tomto auditu nebylo ověřeno nastavení soukromého hlášení repozitáře ani určen bezpečnostní kontakt.

### AUD-006 – Chybí lockfile a hash-locked instalace

**Závažnost:** MEDIUM / procesní  
**Kategorie:** reproducible builds / supply chain  
**Stav:** OTEVŘENO.

**Popis**

`pyproject.toml` používá intervaly verzí a CI instaluje aktuálně dostupné kompatibilní verze. Není přítomen lockfile s přesnými verzemi a hashi.

**Dopad**

Dva buildy ze stejného commitu mohou nainstalovat jiné tranzitivní závislosti. To komplikuje reprodukci chyby, audit a ověření integrity release buildů.

**Doporučená oprava**

Vybrat a schválit nástroj pro lockování závislostí, generovat lockfile pro podporovanou platformu, ověřovat hashe a používat stejný uzamčený soubor v CI i release pipeline. Nástroj nebyl automaticky vybrán, protože není součástí schváleného ADR.

### AUD-007 – Chybí SBOM, podpisy a attestace release artefaktů

**Závažnost:** LOW v současné fázi; vyšší před veřejnou distribucí  
**Kategorie:** release integrity  
**Stav:** OTEVŘENO / ODLOŽENO DO DISTRIBUCE.

**Popis**

Projekt zatím nevydává instalátor ani EXE release artefakt. Proto neexistuje ověřitelný release podpis, SBOM ani build provenance attestation.

**Dopad**

Před veřejnou distribucí by uživatel neměl dostatečný kryptografický podklad pro ověření původu a integrity instalačního balíčku.

**Doporučená oprava**

Před prvním veřejným releasem zavést:
- SBOM (např. SPDX nebo CycloneDX);
- podepisování instalačních artefaktů;
- ověření podpisu při instalaci/aktualizaci;
- build provenance attestation;
- zveřejnění kontrolních součtů;
- bezpečnou správu signing klíčů.

Nyní by implementace release podpisů byla předčasná, protože balíček a distribuce nejsou hotové.

### AUD-008 – Bezpečnostní architektura je zatím návrh, nikoli běžící enforcement

**Závažnost:** INFO / architektonická hranice  
**Kategorie:** security control coverage  
**Stav:** OTEVŘENO – očekávaný stav FOUNDATION.

**Popis**

Bezpečnostní dokumentace definuje Authorization & Scope Gate, akviziční hranice, izolovanou laboratoř, audit a ochranu důkazů. Současný kód však obsahuje pouze runtime status, CLI, UUID parser a desktop shell. Tyto enforcement komponenty zatím neexistují.

**Dopad**

Pokud by budoucí modul akvizice nebo laboratorního výzkumu byl implementován přímo v GUI/CLI bez centrálního enforcementu, vzniklo by riziko obejití bezpečnostních pravidel. V současném buildu však nejsou takové operace dostupné.

**Požadovaná oprava před akvizicí**

- centrální Policy Enforcement Core;
- fail-closed autorizace a scope enforcement;
- audit povolení i zamítnutí;
- oddělení běžného vyšetřování a laboratoře;
- testy, které prokazují, že žádný adapter ani CLI cestou neobejde policy gate;
- kontrola právního titulu a rozsahu před každou citlivou operací.

**Proč není chyba uzavřena**

Je to nepřítomná budoucí schopnost, nikoli chyba existujícího kódu. Musí být implementována před přidáním citlivých operací.

## 4. Pozitivní bezpečnostní kontroly

- CI má `permissions: contents: read`, tedy omezené oprávnění tokenu.
- GUI a CLI zatím nemají síťové funkce ani přístup k zařízení.
- `get_runtime_status()` je side-effect-free.
- Pydantic `RuntimeStatus` je immutable (`frozen=True`).
- UUID parser normalizuje chybovou zprávu a nepřenáší původní hodnotu do výjimky.
- UI zobrazuje pouze statická interní data a kopíruje pouze ne-citlivý diagnostický status.
- Nebyly nalezeny tajné klíče, hesla ani tokeny v kontrolovaných konfiguračních souborech.
- `.gitignore` vylučuje běžné virtuální prostředí, cache, build artefakty a `.env` soubory.
- Bezpečnostní návrh správně rozlišuje PASS, FAIL, UNKNOWN a NOT ACCESSIBLE.

## 5. Prioritizovaný plán nápravy

| Priorita | Úkol | Stav |
|---|---|---|
| P0 | Ověřit CI po type fixu, dependency audit a GUI testy | čeká na poslední run |
| P1 | Zřídit private vulnerability reporting a SECURITY.md | otevřeno |
| P1 | Zvolit lockfile a reprodukovatelné buildy | otevřeno |
| P1 | Threat model desktopu, parserů a importních hranic | doporučeno před ingestem |
| P1 | Policy Enforcement Core před akvizicí | povinné před citlivými funkcemi |
| P2 | SBOM, podpisy a attestace | před prvním releasem |
| P2 | Windows runtime/UI verification | otevřeno |

## 6. Závěr

Současný základ je malý a nemá síťové ani akviziční schopnosti, což výrazně omezuje jeho aktuální útočnou plochu. Audit našel a opravil několik konkrétních problémů v CI a závislostech. Zásadní rizika AGRAT se přesunou do dalších fází: nedůvěryhodné importy, parsery, lokální důkazní databáze, autorizace, izolace a distribuce.

Před implementací těchto oblastí musí být vytvořeny konkrétní threat modely a testy bezpečnostních hranic. Žádný budoucí modul nesmí být považován za bezpečný jen proto, že jeho logika běží lokálně.

**Výsledek auditu:** žádný potvrzený vzdáleně zneužitelný bug v současném minimálním základu; konkrétní CI/supply-chain nálezy opraveny nebo mitigovány; procesní a budoucí architektonické mezery evidovány výše.

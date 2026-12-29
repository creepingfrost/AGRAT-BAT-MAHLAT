# AGRAT Internal Development Notes

**Updated:** 2026-12-29  
**Product status:** FOUNDATION  
**Primary implementation branch:** `main`  
**Technical documentation branch:** `docs/foundation-draft`  
**Language:** English edition, substantively equivalent to the Czech primary document.

> This is an internal engineering record. It is not an end-user guide and does not claim that planned modules have already been implemented.

## 1. Purpose and product direction

AGRAT – BAT MAHLAT is being designed as a civilian, transparent, locally operated platform for mobile intelligence, digital forensics, and security research. The inspiration concerns the breadth of mobile intelligence, not covert device compromise or spyware behavior.

Core product principles:

- collect the maximum security-relevant information that can be obtained legitimately;
- distinguish available evidence from estimates and inaccessible data;
- identify signs of compromise, malware, spyware, and insecure configuration;
- preserve provenance, integrity, and reproducibility of analytical conclusions;
- explain the basis and confidence of each finding;
- keep normal workflows local, without mandatory cloud services;
- separate active vulnerability research from ordinary investigative workflows.

IMEI/TAC is an input for identification and correlation of available data. It is not a network address or authorization to access a device. AGRAT must not imply that an IMEI alone enables access to a phone's internal data.

## 2. Approved architectural decisions

### ADR-001 – target platforms

- Android and iOS are the mobile target platforms.
- Windows is the desktop platform.
- Desktop GUI and CLI share the application and analytical core.
- Documents: `docs/en/decisions/ADR-001-platform-strategy.md` and the Czech equivalent.

### ADR-002 – operating model

- Fully local operation is the default.
- Cases, evidence, analysis, correlation, and reports remain under the operator's control.
- No automatic upload of evidence or case data.
- Optional network enrichment must not be required for the basic workflow.
- Documents: `ADR-002-deployment-model.md` in CS/EN.

### ADR-003 – technology foundation

| Area | Approved technology |
|---|---|
| Primary language | Python 3.13+ |
| Windows GUI | PySide6 / Qt |
| CLI | Typer + Rich |
| Local database | SQLite |
| Validation | Pydantic |
| Cryptographic operations | Cryptography |
| Android adapter | Kotlin only for required native APIs |
| iOS adapter | Swift only for required native APIs |

Python remains the primary language for the application and analytical core. The GUI and CLI must not duplicate analytical logic.

### ADR-004 – evidence storage

Option C was selected: metadata and binary evidence content are stored as BLOBs directly in SQLite. Originals must remain logically separate from working copies. The specific hash algorithm, encryption, key management, schema, and backup/recovery remain separate decisions.

### ADR-005 – data model

ADR-005 remains PROPOSED. Recorded conceptual directions include hybrid relational/JSON attributes, internal integer IDs plus external UUIDs, a graph over existing entities, multi-level relationship assessments, supporting and contradicting sources, and immutable revisions of analytical conclusions. Automation must not independently promote a conclusion to CONFIRMED.

## 3. Security boundaries

Approved principles:

- R-001 Zero-Root Forensics.
- R-002 Least Privilege Acquisition.
- R-003 Capability Detection.
- R-004 Automated Device Security Assessment with PASS, FAIL, UNKNOWN, and NOT ACCESSIBLE states.
- R-005 Vulnerability Intelligence & Defensive Research.
- R-006 Controlled Vulnerability Research & Authorized Testing.

Active exploit PoCs and active testing are allowed only in an authorized isolated laboratory. The normal investigative mode must not execute exploits against a device under investigation. An unknown authorization state denies a protected operation. Inaccessible data never means PASS.

## 4. Implementation history and rationale

### 4.1 Python package foundation

The project uses a `src/` layout and the `agrat` package. Its version is `0.1.0.dev0`. The application service `get_runtime_status()` returns an immutable Pydantic `RuntimeStatus` model.

The current runtime status reports:
- FOUNDATION phase;
- application implementation not ready;
- case management unavailable;
- evidence acquisition unavailable.

This is intentional: the GUI and CLI must show actual implementation state, not present the product vision as a completed feature. The service is side-effect-free and does not access devices or case data.

### 4.2 Identifiers

`src/agrat/domain/identifiers.py` defines `CaseUUID`, `RecordUUID`, and `InternalRecordId` as NewType aliases. The parsers validate UUID syntax and deliberately do not impose a UUID version. Identifier generation and version policy are separate decisions.

### 4.3 CLI

The Typer CLI currently provides:
- `agrat status` – displays current capabilities;
- `agrat version` – prints the package version.

The CLI is a thin presentation adapter over application services. It does not acquire data, access devices, or manipulate cases.

### 4.4 First desktop GUI

On 2026-12-29, the first native PySide6 shell was added:
- `src/agrat/desktop.py`;
- `src/agrat/resources/agrat-icon.svg`;
- `tests/test_desktop.py`;
- entry point `agrat-gui = agrat.desktop:main`.

The interface displays AGRAT identity, version, phase, and actual capability flags from `RuntimeStatus`. Its only action copies diagnostic status to the system clipboard. No controls were added for unimplemented features.

The visual design uses a dark base, steel typography, and restrained blue/red accents consistent with the approved identity. The icon is included as a Python package resource so it does not depend on the working directory.

### 4.5 Test foundation

CI checks:
1. Ruff formatting;
2. Ruff lint;
3. strict mypy over `src`;
4. pip-audit over installed dependencies;
5. pytest with a minimum coverage threshold of 80%.

GUI tests use `QT_QPA_PLATFORM=offscreen` to test Qt widgets in headless CI. Tests cover the title, runtime version, minimum size, icon availability, clipboard content, and icon presence as a package resource.

### 4.6 Dependency and CI hardening

The audit found that the `PySide6` metapackage also downloaded modules unused by the current shell, notably WebEngine and PDF. The dependency was changed to `PySide6-Essentials`, which provides the required base Qt modules while reducing unnecessary package scope.

GitHub Actions were pinned to specific commit SHAs:
- `actions/checkout`: `fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09` (v5);
- `actions/setup-python`: `ece7cb06caefa5fff74198d8649806c4678c61a1` (v6).

`pip-audit` was added to development dependencies. Dependabot was added for weekly Python dependency and GitHub Actions updates.

Rationale: reduce unnecessary components, mitigate mutable GitHub Action tag risk, and continuously check dependencies for known vulnerabilities.

## 5. Security audit – summary

Detailed report: [FOUNDATION Security Audit 2026-12-29](security-audits/2026-12-29-foundation-audit.md).

The review covered the current Python source, tests, `pyproject.toml`, requirements files, GitHub Actions, .gitignore, and security architecture documents.

Findings:
- AUD-001 – mypy found a typing error during QApplication initialization; fixed by constructing QApplication directly.
- AUD-002 – the PySide6 metapackage was unnecessarily broad; replaced with PySide6-Essentials.
- AUD-003 – GitHub Actions used movable tags; pinned to verified commit SHAs.
- AUD-004 – CI lacked automated Python dependency auditing; pip-audit added.
- AUD-005 – no published vulnerability disclosure process; remains open.
- AUD-006 – no lockfile/hash-locked reproducible installation; remains open.
- AUD-007 – no SBOM, release signing, or artifact attestations; deferred until distribution work.
- AUD-008 – target acquisition, authorization, and evidence controls are not yet implemented; the current build has none of these capabilities and runtime status explicitly says so.

No confirmed remotely exploitable application vulnerability was identified in the current minimal foundation. This is not a security certification of the planned platform.

## 6. Git workflow and protection of user changes

Only two existing branches are used:
- `main` for the application and public README;
- `docs/foundation-draft` for technical documentation.

Before writes, branch HEAD and file SHAs are fetched. Changes are published with expected SHA and fast-forward updates. A mismatch stops the operation. Public README files must not contain internal developer instructions; these notes belong only in the documentation branch.

## 7. Verification status

Commit `fd4b1e21dd6bbe5de09e321364ae500e7b0ce349` introduced the QApplication fix, PySide6-Essentials, pinned Actions, and pip-audit. Commit `5b20f7154db6c8db00826a974222c46cd52a51b4` added Dependabot and an icon package-resource test. The test formatting was then corrected. CI subsequently detected a vulnerability in pytest 8.4.2 and a missing EGL system library on headless Ubuntu. Commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c` raised the minimum pytest version to 9.0.3, updated pytest-cov/mypy/Rich ranges, installed Qt runtime libraries, and excluded the local editable package from pip-audit.

Implementation HEAD at the latest notes update: `dceefbdd38b097a2bcd602d792a7d895c2f0a255`. Previous CI run `52577370385` for the preceding commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c`: SUCCESS; 22 tests passed; 93.37 % coverage; pip-audit reported no known vulnerabilities. The new verified Actions v7 are in a separate CI run whose result must be checked.

CI for commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c` completed successfully (run `52577370385`). Ruff format, Ruff lint, mypy, pip-audit, and pytest all passed. A total of 22 tests ran; coverage reached 93.37 % (80 % required). Qt runtime library installation and headless GUI tests also passed. The GUI has not, however, been visually verified on Windows.

## 8. Recommended next steps

1. Complete CI for the latest HEAD and address only failures supported by logs.
2. Verify the GUI on Windows, including scaling, fonts, SVG icon, and clipboard.
3. Prepare a lockfile and reproducible build without automatically moving to unverified versions.
4. Establish a private vulnerability reporting channel and publish a disclosure policy.
5. Threat-model the local desktop workstation, case data, imported artifacts, and parsers.
6. Implement the Policy Enforcement Core before any acquisition capability.
7. Design evidence integrity, hashing, audit, and recovery through separate decisions.
8. Only after GUI verification, address EXE, installer, signing, SBOM, and updates.

## 9. What this record does not claim

- that AGRAT already analyzes Android or iOS;
- that it can obtain data using IMEI;
- that case storage or evidence acquisition is implemented;
- that an installer or EXE is complete;
- that CI for the latest commit has passed;
- that this audit proves the security of future, unimplemented modules.

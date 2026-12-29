# AGRAT Security Audit – FOUNDATION

**Audit ID:** AGRAT-AUDIT-2026-12-29-01  
**Date:** 2026-12-29  
**Scope:** current implementation foundation on the `main` branch  
**Type:** internal bug-bounty-style security review  
**Method:** static review of source code, configuration, tests, and CI; review of the security architecture design  
**Status:** CI for commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c` passed; five technical findings were fixed or mitigated and verified, while four process/architecture items remain open or deferred.

## 1. Executive summary

The audit focused on code that actually exists, not the future product vision. The current application is a small foundation: runtime status, CLI, UUID parser, and the first PySide6 desktop shell. It does not contain mobile data acquisition, case management, network scanning, remote connectivity, forensic evidence parsers, or a laboratory executor.

No remotely exploitable application vulnerability was confirmed within the current scope. However, quality and supply-chain hardening issues were identified that affect the security of future distribution and maintenance. Four findings were fixed or mitigated in code/CI; three remain open process or distribution tasks. One finding records the boundary of the current implementation.

**Important:** “Not found” does not mean “does not exist.” This audit is not a penetration test of a finished product or a security certification.

## 2. Scope and method

### Reviewed components

- `src/agrat/application.py`
- `src/agrat/cli.py`
- `src/agrat/desktop.py`
- `src/agrat/domain/identifiers.py`
- `src/agrat/resources/agrat-icon.svg`
- application, CLI, identifier, and desktop tests
- `pyproject.toml`, `requirements.txt`, `requirements-dev.txt`
- `.github/workflows/quality.yml`
- `.github/dependabot.yml`
- `.gitignore`
- architecture and security model design documents
- approved ADR-001 through ADR-004 and proposed ADR-005

### Review areas

- inputs and validation;
- identifier handling;
- side effects and device access;
- UI and system clipboard;
- dependencies and unnecessary component surface;
- GitHub Actions supply chain;
- automated tests and dependency auditing;
- implementation alignment with declared security boundaries;
- distinction between target architecture and implemented controls.

### Limitations

- no dynamic penetration test of a Windows workstation was performed;
- no parser fuzzing was performed because forensic parsers do not yet exist;
- Android/iOS acquisition was not tested because it is not implemented;
- runtime behavior on a physical device was not tested;
- EXE signing or distribution was not tested because no release package exists;
- CI run `52577370385` for commit `2cdfd5cf43431a6a2da95b6ca998d1475281a72c` completed with SUCCESS. Ruff format, Ruff lint, mypy, pip-audit, and pytest all passed. A total of 22 tests ran with 93.37 % coverage. pip-audit found no known vulnerabilities. This verifies the pytest and Qt system-library fixes on this CI runner. Actions were then updated to verified v7 SHAs; CI for the new commit `dceefbdd38b097a2bcd602d792a7d895c2f0a255` must be checked separately. Windows GUI runtime still requires separate visual verification.

## 3. Findings

### AUD-001 – QApplication initialization typing error

**Severity:** LOW  
**Category:** build integrity / correctness  
**Status:** FIXED, pending final CI confirmation.

**Description**

`src/agrat/desktop.py` used:

```python
app = QApplication.instance() or QApplication(sys.argv)
```

The PySide6 typing definition returns `QCoreApplication | None` from `QApplication.instance()`. Subsequent calls to `setStyle()` and `setFont()` therefore failed strict mypy checks.

**Impact**

CI stopped before pytest. The new desktop shell therefore lacked complete automated verification. This was not a confirmed remote exploitation path, but it was a blocking quality and verifiability defect.

**Fix**

Use direct construction via `QApplication(sys.argv)`, which matches a standalone desktop process entry point and gives static type checking the correct type.

**Why it matters**

Type checking is part of regression prevention. CI failures must not be hidden by disabling mypy or ignoring the affected lines.

### AUD-002 – Excessive Qt dependency component surface

**Severity:** LOW  
**Category:** attack surface / dependency minimization  
**Status:** FIXED, pending final CI confirmation.

**Description**

The `PySide6` dependency installed additional packages beyond the base modules, including Qt WebEngine and PDF modules. The current shell only uses basic Qt Widgets, Core, and Gui.

**Impact**

Unused components increase distribution size, dependency count, maintenance burden, and potential future attack surface. Including WebEngine would be particularly unnecessary when the application does not use it.

**Fix**

The dependency was changed to `PySide6-Essentials>=6.8,<7`. This matches the current GUI scope. If a future module needs another Qt component, it must be added explicitly with justification.

**Why it matters**

Least functionality: do not ship components the application does not need.

### AUD-003 – GitHub Actions referenced only by movable tags

**Severity:** MEDIUM  
**Category:** CI/CD supply chain  
**Status:** FIXED.

**Description**

The workflow used `actions/checkout@v4` and `actions/setup-python@v5`. A tag is a movable reference and is not guaranteed to point to the same commit forever.

**Impact**

A tag retargeting or upstream repository compromise could change code executed in CI without a change to our workflow file. Even with a read-only GITHUB_TOKEN, a compromised action can affect build/test trust and the runner environment.

**Fix**

Actions are pinned to verified commit SHAs:

- checkout v7.0.1: `3d3c42e5aac5ba805825da76410c181273ba90b1`;
- setup-python v7.1.0: `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`.

Both commits originate from official upstream tags and have GitHub verified signatures. Both actions use Node 24.

Comments identify the corresponding versions. Updates must verify that the SHA belongs to the official upstream repository and expected tag.

**Why it matters**

CI is part of the software supply chain. Pinning reduces the possibility of silent changes to executed code.

### AUD-004 – No automated Python dependency audit

**Severity:** MEDIUM  
**Category:** dependency vulnerability management  
**Status:** MITIGATED; verify the current pip-audit run.

**Description**

The original CI ran formatting, lint, type checks, and tests, but did not check installed dependencies against known vulnerabilities. After adding `pip-audit`, the installed test environment was found to contain `pytest 8.4.2`, affected by `PYSEC-2026-1845` / `CVE-2025-71176` / `GHSA-6w46-j5rx-g56g`. The issue concerns temporary directory handling using `/tmp/pytest-of-{user}` on Unix and may allow local denial of service or potential privilege escalation. The fixed version is `9.0.3`. See the [OSV advisory](https://osv.dev/vulnerability/PYSEC-2026-1845).

**Impact**

A known vulnerability in a direct or transitive dependency could remain undetected. This matters especially for forensic software that will eventually parse untrusted files.

**Fix**

- added `pip-audit>=2.7,<3` to development dependencies;
- CI runs `pip-audit --skip-editable`;
- pytest minimum raised to `9.0.3`, because versions through 9.0.2 are affected by CVE-2025-71176;
- pytest-cov minimum raised to 7 and its upper bound widened to 8;
- Dependabot checks for weekly Python package updates.

**Mitigation limits**

pip-audit compares installed versions with known advisories. It does not prove the absence of zero-days, malicious packages, compromised maintainer accounts, or vulnerabilities in our own code.

### AUD-009 – Missing system EGL libraries in headless CI

**Severity:** LOW / build environment  
**Category:** test environment reliability  
**Status:** FIXED AND CI-VERIFIED.

**Description**

After switching GUI tests to PySide6-Essentials, pytest collection on the Ubuntu runner stopped with `ImportError: libEGL.so.1: cannot open shared object file`. Setting `QT_QPA_PLATFORM=offscreen` does not itself install Qt's required system dynamic libraries.

**Impact**

GUI tests did not start, so CI provided no evidence of their functionality.

**Fix**

The workflow now installs `libegl1`, `libgl1`, and `libxkbcommon0` before Python packages. The installation and subsequent Qt tests must be confirmed on the runner.

### AUD-005 – No public security reporting process

**Severity:** LOW / process  
**Category:** vulnerability disclosure  
**Status:** OPEN.

**Description**

No standalone `SECURITY.md` was found defining supported versions, a safe reporting channel, expected response time, and coordinated disclosure rules.

**Impact**

A researcher may lack a clear path to report a sensitive finding safely. A public issue could unintentionally expose reproduction details before a fix is available.

**Recommended remediation**

1. Verify and, if available, enable GitHub Private Vulnerability Reporting.
2. Add `SECURITY.md` with supported versions and reporting instructions.
3. Define acknowledgement, triage, remediation coordination, and disclosure.
4. Do not invent an email address or SLA that is not actually supported.

**Why it is not marked fixed**

This audit did not verify the repository's private reporting configuration or establish a security contact.

### AUD-006 – No lockfile or hash-locked installation

**Severity:** MEDIUM / process  
**Category:** reproducible builds / supply chain  
**Status:** OPEN.

**Description**

`pyproject.toml` uses version ranges and CI installs the currently available compatible versions. No lockfile with exact versions and hashes is present.

**Impact**

Two builds from the same commit may install different transitive dependencies. This complicates bug reproduction, auditing, and verification of release builds.

**Recommended remediation**

Select and approve a dependency-locking tool, generate a lockfile for the supported platform, verify hashes, and use the same locked file in CI and release pipelines. A tool was not selected automatically because it is not part of an approved ADR.

### AUD-007 – No SBOM, signing, or release artifact attestations

**Severity:** LOW at the current stage; higher before public distribution  
**Category:** release integrity  
**Status:** OPEN / DEFERRED UNTIL DISTRIBUTION.

**Description**

The project does not yet publish an installer or EXE release artifact. Therefore, there is no verifiable release signature, SBOM, or build provenance attestation.

**Impact**

Before public distribution, users would lack sufficient cryptographic evidence to verify the origin and integrity of the installer.

**Recommended remediation**

Before the first public release, introduce:
- an SBOM (e.g. SPDX or CycloneDX);
- installer artifact signing;
- signature verification during installation/update;
- build provenance attestation;
- published checksums;
- secure signing-key management.

Implementing release signing now would be premature because packaging and distribution are not ready.

### AUD-008 – Security architecture is a design, not running enforcement

**Severity:** INFO / architectural boundary  
**Category:** security control coverage  
**Status:** OPEN – expected for FOUNDATION.

**Description**

The security documentation defines Authorization & Scope Gate, acquisition boundaries, an isolated lab, audit, and evidence protection. Current code contains only runtime status, CLI, UUID parsing, and the desktop shell. Those enforcement components do not yet exist.

**Impact**

If a future acquisition or laboratory module is implemented directly in GUI/CLI without central enforcement, security rules could be bypassed. The current build does not expose such operations.

**Required remediation before acquisition**

- central Policy Enforcement Core;
- fail-closed authorization and scope enforcement;
- audit both allowed and denied operations;
- separation of normal investigation and laboratory execution;
- tests proving that no adapter or CLI path can bypass the policy gate;
- legal basis and scope checks before each sensitive operation.

**Why it is not closed**

This is a missing future capability, not a defect in existing code. It must be implemented before sensitive operations are added.

## 4. Positive security controls

- CI has `permissions: contents: read`, limiting token permissions.
- GUI and CLI currently have no network features or device access.
- `get_runtime_status()` is side-effect-free.
- Pydantic `RuntimeStatus` is immutable (`frozen=True`).
- UUID parsing normalizes its error message and does not include the original value in the exception.
- The UI displays only static internal data and copies only non-sensitive diagnostic status.
- No secrets, passwords, or tokens were found in the reviewed configuration files.
- `.gitignore` excludes common virtual environments, caches, build artifacts, and `.env` files.
- The security design correctly distinguishes PASS, FAIL, UNKNOWN, and NOT ACCESSIBLE.

## 5. Prioritized remediation plan

| Priority | Task | Status |
|---|---|---|
| P0 | Verify CI after the type fix, dependency audit, and GUI tests | awaiting latest run |
| P1 | Establish private vulnerability reporting and SECURITY.md | open |
| P1 | Select a lockfile and reproducible builds | open |
| P1 | Threat-model desktop, parsers, and import boundaries | recommended before ingestion |
| P1 | Policy Enforcement Core before acquisition | mandatory before sensitive features |
| P2 | SBOM, signing, and attestations | before first release |
| P2 | Windows runtime/UI verification | open |

## 6. Conclusion

The current foundation is small and has no network or acquisition capabilities, which significantly limits its current attack surface. The audit found and fixed several concrete CI and dependency issues. AGRAT's major risks will emerge in later phases: untrusted imports, parsers, local evidence databases, authorization, isolation, and distribution.

Concrete threat models and security-boundary tests must precede implementation of those areas. No future module should be considered secure merely because its logic runs locally.

**Audit result:** no confirmed remotely exploitable bug in the current minimal foundation; concrete CI/supply-chain findings fixed or mitigated; process and future architecture gaps recorded above.

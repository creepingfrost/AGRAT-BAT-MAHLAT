from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STEPS = (
    ("format", [sys.executable, "-m", "ruff", "format", "--check", "."]),
    ("lint", [sys.executable, "-m", "ruff", "check", "."]),
    ("types", [sys.executable, "-m", "mypy", "src"]),
    (
        "tests",
        [
            sys.executable,
            "-m",
            "pytest",
            "--cov=agrat",
            "--cov-report=term-missing",
            "--cov-fail-under=80",
        ],
    ),
    ("audit", [sys.executable, "-m", "pip_audit", "--skip-editable"]),
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the same core checks used by AGRAT CI.")
    parser.add_argument(
        "--skip-audit",
        action="store_true",
        help="Skip dependency vulnerability auditing when offline.",
    )
    parser.add_argument(
        "--install",
        action="store_true",
        help="Install the editable project and development dependencies first.",
    )
    args = parser.parse_args()

    env = os.environ.copy()
    env.setdefault("QT_QPA_PLATFORM", "offscreen")

    if args.install:
        command = [sys.executable, "-m", "pip", "install", "-e", ".[dev]"]
        result = subprocess.run(command, cwd=ROOT, env=env, check=False)
        if result.returncode:
            return result.returncode

    failures: list[tuple[str, int]] = []
    for name, command in STEPS:
        if name == "audit" and args.skip_audit:
            continue
        print(f"\n=== AGRAT CI: {name} ===", flush=True)
        try:
            result = subprocess.run(command, cwd=ROOT, env=env, check=False)
        except OSError as error:
            print(f"Unable to run {name}: {error}", file=sys.stderr)
            failures.append((name, 127))
            continue
        if result.returncode:
            failures.append((name, result.returncode))

    if failures:
        print("\nFailed checks:", file=sys.stderr)
        for name, code in failures:
            print(f" - {name}: exit {code}", file=sys.stderr)
        return 1

    print("\nAll selected AGRAT checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

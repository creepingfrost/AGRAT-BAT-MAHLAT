"""Local SQLite storage for test-beta case metadata only."""

from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator


SCHEMA_VERSION = 1


def default_database_path() -> Path:
    """Resolve the per-user local database path without creating it."""
    root = os.environ.get("LOCALAPPDATA")
    if root:
        base = Path(root) / "AGRAT"
    else:
        base = Path.home() / ".local" / "share" / "agrat"
    return base / "agrat-beta.sqlite3"


class CaseDatabase:
    """Small SQLite boundary; stores metadata only, never evidence binaries."""

    def __init__(self, path: Path | None = None) -> None:
        self.path = path or default_database_path()

    def connect(self) -> sqlite3.Connection:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.path, timeout=10)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA busy_timeout = 10000")
        return connection

    @contextmanager
    def session(self) -> Iterator[sqlite3.Connection]:
        connection = self.connect()
        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def initialize(self) -> None:
        with self.session() as connection:
            connection.execute("PRAGMA journal_mode = WAL")
            version = connection.execute("PRAGMA user_version").fetchone()[0]
            if version > SCHEMA_VERSION:
                raise RuntimeError(
                    f"Database schema {version} is newer than supported {SCHEMA_VERSION}."
                )
            if version == 0:
                connection.executescript(
                    """
                    CREATE TABLE cases (
                        case_uuid TEXT PRIMARY KEY,
                        title TEXT NOT NULL CHECK(length(title) BETWEEN 3 AND 160),
                        purpose TEXT NOT NULL CHECK(length(purpose) BETWEEN 3 AND 2000),
                        status TEXT NOT NULL CHECK(status IN
                            ('DRAFT', 'OPEN', 'SUSPENDED', 'CLOSED')),
                        authorization_basis TEXT NOT NULL,
                        authorization_reference TEXT NOT NULL,
                        authorization_scope TEXT NOT NULL,
                        authorized_by TEXT NOT NULL,
                        authorization_verified_at TEXT NOT NULL,
                        responsible_analyst TEXT NOT NULL,
                        created_at TEXT NOT NULL,
                        updated_at TEXT NOT NULL
                    );
                    CREATE INDEX idx_cases_created_at ON cases(created_at DESC);
                    PRAGMA user_version = 1;
                    """
                )

    def rows(self) -> Iterator[sqlite3.Row]:
        self.initialize()
        with self.session() as connection:
            yield from connection.execute(
                "SELECT * FROM cases ORDER BY created_at DESC, case_uuid"
            )

    def get(self, case_uuid: str) -> sqlite3.Row | None:
        self.initialize()
        with self.session() as connection:
            return connection.execute(
                "SELECT * FROM cases WHERE case_uuid = ?", (case_uuid,)
            ).fetchone()

    def insert(self, values: tuple[str, ...]) -> None:
        self.initialize()
        with self.session() as connection:
            connection.execute(
                """
                INSERT INTO cases (
                    case_uuid, title, purpose, status, authorization_basis,
                    authorization_reference, authorization_scope, authorized_by,
                    authorization_verified_at, responsible_analyst, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                values,
            )

    def update_status(self, case_uuid: str, status: str, updated_at: str) -> bool:
        self.initialize()
        with self.session() as connection:
            cursor = connection.execute(
                "UPDATE cases SET status = ?, updated_at = ? WHERE case_uuid = ?",
                (status, updated_at, case_uuid),
            )
            return cursor.rowcount == 1

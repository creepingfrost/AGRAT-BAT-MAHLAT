from __future__ import annotations

from pathlib import Path

import pytest

from agrat.case_service import (
    CaseNotFoundError,
    CaseService,
    InvalidCaseTransitionError,
)
from agrat.domain import CaseStatus
from agrat.storage import CaseDatabase


@pytest.fixture
def service(tmp_path: Path) -> CaseService:
    return CaseService(CaseDatabase(tmp_path / "test-cases.sqlite3"))


def create_case(service: CaseService):
    return service.create(
        title="Synthetic test case",
        purpose="Verify local metadata storage and lifecycle operations.",
        authorization_basis="Synthetic test authorization",
        authorization_reference="TEST-AUTH-001",
        authorization_scope="Synthetic metadata only; no real device or evidence.",
        authorized_by="Test owner",
        responsible_analyst="Test analyst",
    )


def test_create_and_list_case_persists_metadata(service: CaseService) -> None:
    created = create_case(service)

    records = service.list_cases()

    assert len(records) == 1
    assert records[0]["case_uuid"] == str(created.case_uuid)
    assert records[0]["title"] == "Synthetic test case"
    assert records[0]["status"] == "DRAFT"
    assert records[0]["authorization_reference"] == "TEST-AUTH-001"


def test_case_can_be_retrieved_by_uuid(service: CaseService) -> None:
    created = create_case(service)

    record = service.get(str(created.case_uuid))

    assert record["purpose"].startswith("Verify local metadata")


def test_unknown_case_is_reported(service: CaseService) -> None:
    with pytest.raises(CaseNotFoundError):
        service.get("d4a9a54c-b0e6-4ff7-9e83-0fa3a8b34e12")


def test_case_status_transitions_follow_lifecycle(service: CaseService) -> None:
    created = create_case(service)
    case_uuid = str(created.case_uuid)

    service.set_status(case_uuid, CaseStatus.OPEN)
    service.set_status(case_uuid, CaseStatus.SUSPENDED)
    service.set_status(case_uuid, CaseStatus.OPEN)

    assert service.get(case_uuid)["status"] == "OPEN"


def test_closed_case_cannot_be_reopened(service: CaseService) -> None:
    created = create_case(service)
    case_uuid = str(created.case_uuid)

    service.set_status(case_uuid, CaseStatus.CLOSED)
    with pytest.raises(InvalidCaseTransitionError):
        service.set_status(case_uuid, CaseStatus.OPEN)


def test_draft_can_be_closed_without_being_opened(service: CaseService) -> None:
    created = create_case(service)
    case_uuid = str(created.case_uuid)

    service.set_status(case_uuid, CaseStatus.CLOSED)

    assert service.get(case_uuid)["status"] == "CLOSED"


def test_database_schema_is_versioned(service: CaseService) -> None:
    service.database.initialize()

    with service.database.connect() as connection:
        assert connection.execute("PRAGMA user_version").fetchone()[0] == 1


def test_database_is_created_only_under_requested_path(tmp_path: Path) -> None:
    path = tmp_path / "isolated" / "beta.sqlite3"
    database = CaseDatabase(path)

    database.initialize()

    assert path.is_file()
    assert not (tmp_path / "agrat-beta.sqlite3").exists()

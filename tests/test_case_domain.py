from datetime import datetime, timezone
from uuid import UUID

import pytest
from pydantic import ValidationError

from agrat.domain import (
    CaseAuthorization,
    CaseRecord,
    CaseStatus,
    parse_case_uuid,
    utc_now,
)


def valid_authorization(**overrides) -> CaseAuthorization:
    values = {
        "basis": "Written authorization for an internal security review",
        "reference": "AUTH-2026-001",
        "scope": "Analysis of the explicitly listed test device and supplied exports",
        "authorized_by": "Security owner",
        "verified_at": datetime(2026, 12, 29, 12, 0, tzinfo=timezone.utc),
    }
    values.update(overrides)
    return CaseAuthorization(**values)


def valid_case(**overrides) -> CaseRecord:
    values = {
        "case_uuid": parse_case_uuid("d4a9a54c-b0e6-4ff7-9e83-0fa3a8b34e12"),
        "title": "Internal device review",
        "purpose": "Review supplied diagnostic exports for the approved assessment.",
        "status": CaseStatus.DRAFT,
        "authorization": valid_authorization(),
        "responsible_analyst": "Forensics analyst",
        "created_at": datetime(2026, 12, 29, 12, 5, tzinfo=timezone.utc),
    }
    values.update(overrides)
    return CaseRecord(**values)


def test_case_contract_accepts_declared_metadata() -> None:
    case = valid_case()

    assert case.status is CaseStatus.DRAFT
    assert case.case_uuid == UUID("d4a9a54c-b0e6-4ff7-9e83-0fa3a8b34e12")
    assert case.authorization.reference == "AUTH-2026-001"


def test_case_contract_is_immutable() -> None:
    case = valid_case()

    with pytest.raises(ValidationError):
        case.title = "Changed"  # type: ignore[misc]


def test_authorization_requires_timezone_aware_timestamp() -> None:
    with pytest.raises(ValidationError):
        valid_authorization(verified_at=datetime(2026, 12, 29, 12, 0))


def test_case_requires_timezone_aware_creation_timestamp() -> None:
    with pytest.raises(ValidationError):
        valid_case(created_at=datetime(2026, 12, 29, 12, 5))


@pytest.mark.parametrize("title", ["", "ab", " " * 3])
def test_case_rejects_empty_or_too_short_title(title: str) -> None:
    with pytest.raises(ValidationError):
        valid_case(title=title)


def test_case_rejects_unknown_fields() -> None:
    with pytest.raises(ValidationError):
        valid_case(unapproved_field="not allowed")


def test_utc_now_returns_timezone_aware_value() -> None:
    current = utc_now()

    assert current.tzinfo is not None
    assert current.utcoffset() is not None

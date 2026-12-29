"""Use cases for local case metadata in the test beta."""

from __future__ import annotations

from uuid import uuid4

from agrat.domain import (
    CaseAuthorization,
    CaseRecord,
    CaseStatus,
    parse_case_uuid,
    utc_now,
)
from agrat.storage import CaseDatabase


_ALLOWED_TRANSITIONS = {
    CaseStatus.DRAFT: {CaseStatus.OPEN, CaseStatus.CLOSED},
    CaseStatus.OPEN: {CaseStatus.SUSPENDED, CaseStatus.CLOSED},
    CaseStatus.SUSPENDED: {CaseStatus.OPEN, CaseStatus.CLOSED},
    CaseStatus.CLOSED: set(),
}


class CaseNotFoundError(LookupError):
    """Raised when a requested case does not exist."""


class InvalidCaseTransitionError(ValueError):
    """Raised when a case lifecycle transition is not permitted."""


class CaseService:
    """Application service; all persistence is delegated to CaseDatabase."""

    def __init__(self, database: CaseDatabase | None = None) -> None:
        self.database = database or CaseDatabase()

    def create(
        self,
        *,
        title: str,
        purpose: str,
        authorization_basis: str,
        authorization_reference: str,
        authorization_scope: str,
        authorized_by: str,
        responsible_analyst: str,
    ) -> CaseRecord:
        now = utc_now()
        authorization = CaseAuthorization(
            basis=authorization_basis,
            reference=authorization_reference,
            scope=authorization_scope,
            authorized_by=authorized_by,
            verified_at=now,
        )
        record = CaseRecord(
            case_uuid=parse_case_uuid(uuid4()),
            title=title,
            purpose=purpose,
            authorization=authorization,
            responsible_analyst=responsible_analyst,
            created_at=now,
        )
        timestamp = now.isoformat()
        self.database.insert(
            (
                str(record.case_uuid),
                record.title,
                record.purpose,
                record.status.value,
                authorization.basis,
                authorization.reference,
                authorization.scope,
                authorization.authorized_by,
                authorization.verified_at.isoformat(),
                record.responsible_analyst,
                timestamp,
                timestamp,
            )
        )
        return record

    def list_cases(self) -> list[dict[str, str]]:
        return [dict(row) for row in self.database.rows()]

    def get(self, case_uuid: str) -> dict[str, str]:
        row = self.database.get(str(parse_case_uuid(case_uuid)))
        if row is None:
            raise CaseNotFoundError(f"Case not found: {case_uuid}")
        return dict(row)

    def set_status(self, case_uuid: str, status: CaseStatus) -> None:
        current = self.get(case_uuid)
        current_status = CaseStatus(current["status"])
        if status not in _ALLOWED_TRANSITIONS[current_status]:
            raise InvalidCaseTransitionError(
                f"Transition {current_status.value} -> {status.value} is not allowed."
            )
        if not self.database.update_status(
            current["case_uuid"], status.value, utc_now().isoformat()
        ):
            raise CaseNotFoundError(f"Case not found: {case_uuid}")

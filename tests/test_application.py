import unittest
from datetime import datetime, timezone

from pydantic import ValidationError

from agrat.application import (
    CaseDraftRequest,
    RuntimeStatus,
    get_runtime_status,
    validate_case_draft,
)
from agrat.domain import CaseAuthorization, CaseRecord, parse_case_uuid


class RuntimeStatusTests(unittest.TestCase):
    def test_status_is_explicitly_non_production(self) -> None:
        status = get_runtime_status()

        self.assertEqual(status.phase, "FOUNDATION")
        self.assertFalse(status.implementation_ready)
        self.assertFalse(status.case_storage_available)
        self.assertFalse(status.evidence_acquisition_available)

    def test_status_model_is_immutable(self) -> None:
        status = RuntimeStatus()

        with self.assertRaises(ValidationError):
            status.phase = "PRODUCTION"  # type: ignore[misc]


class CaseDraftApplicationTests(unittest.TestCase):
    def make_case(self) -> CaseRecord:
        authorization = CaseAuthorization(
            basis="Written authorization for an internal assessment",
            reference="AUTH-001",
            scope="Supplied diagnostics for one test device",
            authorized_by="Security owner",
            verified_at=datetime(2026, 12, 29, 12, 0, tzinfo=timezone.utc),
        )
        return CaseRecord(
            case_uuid=parse_case_uuid("d4a9a54c-b0e6-4ff7-9e83-0fa3a8b34e12"),
            title="Internal device review",
            purpose="Review supplied diagnostic exports.",
            authorization=authorization,
            responsible_analyst="Forensics analyst",
            created_at=datetime(2026, 12, 29, 12, 5, tzinfo=timezone.utc),
        )

    def test_case_draft_validation_returns_the_domain_contract(self) -> None:
        case = self.make_case()

        validated = validate_case_draft(CaseDraftRequest(case=case))

        self.assertIs(validated, case)
        self.assertEqual(validated.title, "Internal device review")

    def test_case_draft_request_rejects_extra_fields(self) -> None:
        with self.assertRaises(ValidationError):
            CaseDraftRequest(case=self.make_case(), persist=True)  # type: ignore[call-arg]


if __name__ == "__main__":
    unittest.main()

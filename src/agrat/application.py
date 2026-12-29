"""Side-effect-free application services for the initial development stage."""

from typing import Literal

from pydantic import BaseModel, ConfigDict

from agrat import __version__
from agrat.domain import CaseRecord


class RuntimeStatus(BaseModel):
    """Explicit description of what this early build does and does not provide."""

    model_config = ConfigDict(frozen=True)

    application: Literal["AGRAT – BAT MAHLAT"] = "AGRAT – BAT MAHLAT"
    version: str = __version__
    phase: Literal["FOUNDATION"] = "FOUNDATION"
    implementation_ready: bool = False
    case_storage_available: bool = False
    evidence_acquisition_available: bool = False


class CaseDraftRequest(BaseModel):
    """Validated request boundary for preparing a case record.

    This DTO validates supplied metadata only; it performs no persistence,
    authorization decision, device access, or evidence acquisition.
    """

    model_config = ConfigDict(frozen=True, extra="forbid")

    case: CaseRecord


def validate_case_draft(request: CaseDraftRequest) -> CaseRecord:
    """Return a validated immutable case contract without side effects."""

    return request.case


def get_runtime_status() -> RuntimeStatus:
    """Return local application status without touching devices or case data."""

    return RuntimeStatus()

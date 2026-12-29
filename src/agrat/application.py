"""Application contracts and services for the AGRAT test beta."""

from typing import Literal

from pydantic import BaseModel, ConfigDict

from agrat import __version__
from agrat.case_service import CaseService
from agrat.domain import CaseRecord


class RuntimeStatus(BaseModel):
    """Capabilities implemented by this beta build."""

    model_config = ConfigDict(frozen=True)

    application: Literal["AGRAT – BAT MAHLAT"] = "AGRAT – BAT MAHLAT"
    version: str = __version__
    phase: Literal["BETA"] = "BETA"
    implementation_ready: bool = True
    case_storage_available: bool = True
    evidence_acquisition_available: bool = False


class CaseDraftRequest(BaseModel):
    """Validated request boundary; this DTO itself has no persistence effects."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    case: CaseRecord


def validate_case_draft(request: CaseDraftRequest) -> CaseRecord:
    """Return a validated immutable case contract without side effects."""

    return request.case


def get_runtime_status() -> RuntimeStatus:
    """Return the capabilities of the installed beta build."""

    return RuntimeStatus()


def get_case_service() -> CaseService:
    """Build the default local case service."""

    return CaseService()

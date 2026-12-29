"""Side-effect-free application services for the initial development stage."""

from typing import Literal

from pydantic import BaseModel, ConfigDict

from agrat import __version__


class RuntimeStatus(BaseModel):
    """Explicit description of what this early build does and does not provide."""

    model_config = ConfigDict(frozen=True)

    application: Literal["AGRAT – BAT MAHLAT"] = "AGRAT – BAT MAHLAT"
    version: str = __version__
    phase: Literal["FOUNDATION"] = "FOUNDATION"
    implementation_ready: bool = False
    case_storage_available: bool = False
    evidence_acquisition_available: bool = False


def get_runtime_status() -> RuntimeStatus:
    """Return local application status without touching devices or case data."""

    return RuntimeStatus()

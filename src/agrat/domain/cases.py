"""Case-domain contracts shared by the GUI, CLI, and persistence adapters."""

from datetime import datetime, timezone
from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, field_validator

from agrat.domain.identifiers import CaseUUID


class CaseStatus(StrEnum):
    """Lifecycle labels for a case record; transitions are handled by services."""

    DRAFT = "DRAFT"
    OPEN = "OPEN"
    SUSPENDED = "SUSPENDED"
    CLOSED = "CLOSED"


class CaseAuthorization(BaseModel):
    """Declared basis and limits for work on a case.

    This declaration is an auditable record supplied by an operator. It is not
    legal advice and does not independently establish legal authority.
    """

    model_config = ConfigDict(frozen=True, extra="forbid")

    basis: Annotated[str, Field(min_length=3, max_length=500)]
    reference: Annotated[str, Field(min_length=1, max_length=200)]
    scope: Annotated[str, Field(min_length=3, max_length=2000)]
    authorized_by: Annotated[str, Field(min_length=2, max_length=200)]
    verified_at: datetime

    @field_validator("basis", "reference", "scope", "authorized_by", mode="before")
    @classmethod
    def normalize_text(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("verified_at")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Authorization timestamp must include a timezone.")
        return value


class CaseRecord(BaseModel):
    """Immutable case metadata contract.

    This model does not persist data, acquire device content, or assert that
    the declared authorization has been legally verified.
    """

    model_config = ConfigDict(frozen=True, extra="forbid")

    case_uuid: CaseUUID
    title: Annotated[str, Field(min_length=3, max_length=160)]
    purpose: Annotated[str, Field(min_length=3, max_length=2000)]
    status: CaseStatus = CaseStatus.DRAFT
    authorization: CaseAuthorization
    responsible_analyst: Annotated[str, Field(min_length=2, max_length=200)]
    created_at: datetime

    @field_validator("title", "purpose", "responsible_analyst", mode="before")
    @classmethod
    def normalize_text(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("created_at")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Case creation timestamp must include a timezone.")
        return value


def utc_now() -> datetime:
    """Return an aware UTC timestamp for an explicitly created domain record."""

    return datetime.now(timezone.utc)

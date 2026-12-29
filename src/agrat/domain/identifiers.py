"""Typed identifiers shared by domain and persistence layers.

UUID version selection and identifier generation are deliberately left to a
separate approved design decision. These helpers only parse and type existing IDs.
"""

from typing import NewType
from uuid import UUID

CaseUUID = NewType("CaseUUID", UUID)
RecordUUID = NewType("RecordUUID", UUID)
InternalRecordId = NewType("InternalRecordId", int)


def _parse_uuid(value: str | UUID) -> UUID:
    if isinstance(value, UUID):
        return value
    if not isinstance(value, str):
        raise ValueError("Invalid UUID value.")
    try:
        return UUID(value)
    except ValueError as exc:
        raise ValueError("Invalid UUID value.") from exc


def parse_case_uuid(value: str | UUID) -> CaseUUID:
    """Parse a case UUID without imposing a UUID version policy."""

    return CaseUUID(_parse_uuid(value))


def parse_record_uuid(value: str | UUID) -> RecordUUID:
    """Parse a record UUID without imposing a UUID version policy."""

    return RecordUUID(_parse_uuid(value))

from uuid import UUID, uuid4

import pytest

from agrat.domain.identifiers import (
    CaseUUID,
    RecordUUID,
    parse_case_uuid,
    parse_record_uuid,
)


def test_case_uuid_accepts_uuid_object_and_string() -> None:
    value = uuid4()

    assert parse_case_uuid(value) == CaseUUID(value)
    assert parse_case_uuid(str(value)) == CaseUUID(value)


def test_record_uuid_accepts_uuid_object_and_string() -> None:
    value = uuid4()

    assert parse_record_uuid(value) == RecordUUID(value)
    assert parse_record_uuid(str(value)) == RecordUUID(value)


@pytest.mark.parametrize("parser", [parse_case_uuid, parse_record_uuid])
@pytest.mark.parametrize("value", ["not-a-uuid", "", None, 123, b"not-a-uuid"])
def test_uuid_parser_rejects_invalid_input(parser, value) -> None:
    with pytest.raises(ValueError, match="Invalid UUID value"):
        parser(value)


def test_parser_does_not_force_a_uuid_version() -> None:
    value = UUID("00000000-0000-0000-0000-000000000001")

    assert parse_record_uuid(value) == RecordUUID(value)

from typing import Literal

FieldSpecType = Literal["boolean", "number", "string"]

FIELD_SPEC_TYPE_VALUES: set[FieldSpecType] = {
    "boolean",
    "number",
    "string",
}


def check_field_spec_type(value: str) -> FieldSpecType:
    if value in FIELD_SPEC_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FIELD_SPEC_TYPE_VALUES!r}"
    )

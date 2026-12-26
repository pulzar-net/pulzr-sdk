from typing import Literal

DatasheetContentType = Literal["application/pdf", "image/jpeg", "image/png"]

DATASHEET_CONTENT_TYPE_VALUES: set[DatasheetContentType] = {
    "application/pdf",
    "image/jpeg",
    "image/png",
}


def check_datasheet_content_type(value: str) -> DatasheetContentType:
    if value in DATASHEET_CONTENT_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DATASHEET_CONTENT_TYPE_VALUES!r}"
    )

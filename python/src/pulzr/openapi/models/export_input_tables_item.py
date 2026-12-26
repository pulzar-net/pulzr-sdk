from typing import Literal

ExportInputTablesItem = Literal["fields", "readings", "uplinks"]

EXPORT_INPUT_TABLES_ITEM_VALUES: set[ExportInputTablesItem] = {
    "fields",
    "readings",
    "uplinks",
}


def check_export_input_tables_item(value: str) -> ExportInputTablesItem:
    if value in EXPORT_INPUT_TABLES_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EXPORT_INPUT_TABLES_ITEM_VALUES!r}"
    )

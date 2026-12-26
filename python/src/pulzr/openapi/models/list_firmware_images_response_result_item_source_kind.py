from typing import Literal

ListFirmwareImagesResponseResultItemSourceKind = Literal["build", "release"]

LIST_FIRMWARE_IMAGES_RESPONSE_RESULT_ITEM_SOURCE_KIND_VALUES: set[
    ListFirmwareImagesResponseResultItemSourceKind
] = {
    "build",
    "release",
}


def check_list_firmware_images_response_result_item_source_kind(
    value: str,
) -> ListFirmwareImagesResponseResultItemSourceKind:
    if value in LIST_FIRMWARE_IMAGES_RESPONSE_RESULT_ITEM_SOURCE_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_FIRMWARE_IMAGES_RESPONSE_RESULT_ITEM_SOURCE_KIND_VALUES!r}"
    )

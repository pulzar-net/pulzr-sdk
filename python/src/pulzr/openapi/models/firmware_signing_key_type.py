from typing import Literal

FirmwareSigningKeyType = Literal["ecdsa-p256", "ed25519", "rsa-2048", "rsa-3072"]

FIRMWARE_SIGNING_KEY_TYPE_VALUES: set[FirmwareSigningKeyType] = {
    "ecdsa-p256",
    "ed25519",
    "rsa-2048",
    "rsa-3072",
}


def check_firmware_signing_key_type(value: str) -> FirmwareSigningKeyType:
    if value in FIRMWARE_SIGNING_KEY_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FIRMWARE_SIGNING_KEY_TYPE_VALUES!r}"
    )

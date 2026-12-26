from typing import Literal

BasicStationCredentialKind = Literal["certificate", "token"]

BASIC_STATION_CREDENTIAL_KIND_VALUES: set[BasicStationCredentialKind] = {
    "certificate",
    "token",
}


def check_basic_station_credential_kind(value: str) -> BasicStationCredentialKind:
    if value in BASIC_STATION_CREDENTIAL_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BASIC_STATION_CREDENTIAL_KIND_VALUES!r}"
    )

from typing import Literal

BasicStationCredentialIssuedVia = Literal["bundle", "cups"]

BASIC_STATION_CREDENTIAL_ISSUED_VIA_VALUES: set[BasicStationCredentialIssuedVia] = {
    "bundle",
    "cups",
}


def check_basic_station_credential_issued_via(
    value: str,
) -> BasicStationCredentialIssuedVia:
    if value in BASIC_STATION_CREDENTIAL_ISSUED_VIA_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BASIC_STATION_CREDENTIAL_ISSUED_VIA_VALUES!r}"
    )

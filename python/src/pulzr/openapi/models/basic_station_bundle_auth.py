from typing import Literal

BasicStationBundleAuth = Literal["certificate", "token"]

BASIC_STATION_BUNDLE_AUTH_VALUES: set[BasicStationBundleAuth] = {
    "certificate",
    "token",
}


def check_basic_station_bundle_auth(value: str) -> BasicStationBundleAuth:
    if value in BASIC_STATION_BUNDLE_AUTH_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BASIC_STATION_BUNDLE_AUTH_VALUES!r}"
    )

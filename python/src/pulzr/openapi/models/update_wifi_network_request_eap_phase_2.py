from typing import Literal

UpdateWifiNetworkRequestEapPhase2 = Literal["MSCHAPV2", "PAP"]

UPDATE_WIFI_NETWORK_REQUEST_EAP_PHASE_2_VALUES: set[
    UpdateWifiNetworkRequestEapPhase2
] = {
    "MSCHAPV2",
    "PAP",
}


def check_update_wifi_network_request_eap_phase_2(
    value: str,
) -> UpdateWifiNetworkRequestEapPhase2:
    if value in UPDATE_WIFI_NETWORK_REQUEST_EAP_PHASE_2_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_WIFI_NETWORK_REQUEST_EAP_PHASE_2_VALUES!r}"
    )

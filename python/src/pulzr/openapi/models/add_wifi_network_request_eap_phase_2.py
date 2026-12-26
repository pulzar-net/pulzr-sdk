from typing import Literal

AddWifiNetworkRequestEapPhase2 = Literal["MSCHAPV2", "PAP"]

ADD_WIFI_NETWORK_REQUEST_EAP_PHASE_2_VALUES: set[AddWifiNetworkRequestEapPhase2] = {
    "MSCHAPV2",
    "PAP",
}


def check_add_wifi_network_request_eap_phase_2(
    value: str,
) -> AddWifiNetworkRequestEapPhase2:
    if value in ADD_WIFI_NETWORK_REQUEST_EAP_PHASE_2_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_WIFI_NETWORK_REQUEST_EAP_PHASE_2_VALUES!r}"
    )

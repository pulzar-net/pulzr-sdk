from typing import Literal

GetMqttConnectionResponseLastAttemptOutcome = Literal["allowed", "denied"]

GET_MQTT_CONNECTION_RESPONSE_LAST_ATTEMPT_OUTCOME_VALUES: set[
    GetMqttConnectionResponseLastAttemptOutcome
] = {
    "allowed",
    "denied",
}


def check_get_mqtt_connection_response_last_attempt_outcome(
    value: str,
) -> GetMqttConnectionResponseLastAttemptOutcome:
    if value in GET_MQTT_CONNECTION_RESPONSE_LAST_ATTEMPT_OUTCOME_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_MQTT_CONNECTION_RESPONSE_LAST_ATTEMPT_OUTCOME_VALUES!r}"
    )

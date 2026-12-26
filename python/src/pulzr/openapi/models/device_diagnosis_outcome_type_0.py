from typing import Literal

DeviceDiagnosisOutcomeType0 = Literal["confirmed", "refuted"]

DEVICE_DIAGNOSIS_OUTCOME_TYPE_0_VALUES: set[DeviceDiagnosisOutcomeType0] = {
    "confirmed",
    "refuted",
}


def check_device_diagnosis_outcome_type_0(value: str) -> DeviceDiagnosisOutcomeType0:
    if value in DEVICE_DIAGNOSIS_OUTCOME_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_DIAGNOSIS_OUTCOME_TYPE_0_VALUES!r}"
    )

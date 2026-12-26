from typing import Literal

DeviceDiagnosisOutcomeSourceType0 = Literal["auto", "person"]

DEVICE_DIAGNOSIS_OUTCOME_SOURCE_TYPE_0_VALUES: set[
    DeviceDiagnosisOutcomeSourceType0
] = {
    "auto",
    "person",
}


def check_device_diagnosis_outcome_source_type_0(
    value: str,
) -> DeviceDiagnosisOutcomeSourceType0:
    if value in DEVICE_DIAGNOSIS_OUTCOME_SOURCE_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_DIAGNOSIS_OUTCOME_SOURCE_TYPE_0_VALUES!r}"
    )

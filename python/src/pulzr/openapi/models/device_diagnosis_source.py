from typing import Literal

DeviceDiagnosisSource = Literal["model", "rules"]

DEVICE_DIAGNOSIS_SOURCE_VALUES: set[DeviceDiagnosisSource] = {
    "model",
    "rules",
}


def check_device_diagnosis_source(value: str) -> DeviceDiagnosisSource:
    if value in DEVICE_DIAGNOSIS_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_DIAGNOSIS_SOURCE_VALUES!r}"
    )

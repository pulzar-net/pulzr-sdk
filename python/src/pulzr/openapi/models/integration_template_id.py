from typing import Literal

IntegrationTemplateId = Literal[
    "akenza",
    "aws_iot_core",
    "azure_iot_hub",
    "datacake",
    "influxdb",
    "s3",
    "tagoio",
    "thingsboard",
    "ubidots",
]

INTEGRATION_TEMPLATE_ID_VALUES: set[IntegrationTemplateId] = {
    "akenza",
    "aws_iot_core",
    "azure_iot_hub",
    "datacake",
    "influxdb",
    "s3",
    "tagoio",
    "thingsboard",
    "ubidots",
}


def check_integration_template_id(value: str) -> IntegrationTemplateId:
    if value in INTEGRATION_TEMPLATE_ID_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INTEGRATION_TEMPLATE_ID_VALUES!r}"
    )

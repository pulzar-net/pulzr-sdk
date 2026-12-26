from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.firmware_deployment_finished_data_failure_stage import (
    FirmwareDeploymentFinishedDataFailureStage,
    check_firmware_deployment_finished_data_failure_stage,
)

T = TypeVar("T", bound="FirmwareDeploymentFinishedDataFailure")


@_attrs_define
class FirmwareDeploymentFinishedDataFailure:
    """
    Attributes:
        dev_eui (str):
        stage (FirmwareDeploymentFinishedDataFailureStage):
        error (str):
    """

    dev_eui: str
    stage: FirmwareDeploymentFinishedDataFailureStage
    error: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        stage: str = self.stage

        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "stage": stage,
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        stage = check_firmware_deployment_finished_data_failure_stage(d.pop("stage"))

        error = d.pop("error")

        firmware_deployment_finished_data_failure = cls(
            dev_eui=dev_eui,
            stage=stage,
            error=error,
        )

        firmware_deployment_finished_data_failure.additional_properties = d
        return firmware_deployment_finished_data_failure

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

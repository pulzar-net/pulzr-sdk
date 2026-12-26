from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.firmware_deployment_finished_data_status import (
    FirmwareDeploymentFinishedDataStatus,
    check_firmware_deployment_finished_data_status,
)

if TYPE_CHECKING:
    from ..models.firmware_deployment_finished_data_deployment import (
        FirmwareDeploymentFinishedDataDeployment,
    )
    from ..models.firmware_deployment_finished_data_devices import (
        FirmwareDeploymentFinishedDataDevices,
    )
    from ..models.firmware_deployment_finished_data_failure import (
        FirmwareDeploymentFinishedDataFailure,
    )


T = TypeVar("T", bound="FirmwareDeploymentFinishedData")


@_attrs_define
class FirmwareDeploymentFinishedData:
    """
    Attributes:
        deployment (FirmwareDeploymentFinishedDataDeployment):
        status (FirmwareDeploymentFinishedDataStatus):
        devices (FirmwareDeploymentFinishedDataDevices):
        failures (list[FirmwareDeploymentFinishedDataFailure]):
    """

    deployment: FirmwareDeploymentFinishedDataDeployment
    status: FirmwareDeploymentFinishedDataStatus
    devices: FirmwareDeploymentFinishedDataDevices
    failures: list[FirmwareDeploymentFinishedDataFailure]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployment = self.deployment.to_dict()

        status: str = self.status

        devices = self.devices.to_dict()

        failures = []
        for failures_item_data in self.failures:
            failures_item = failures_item_data.to_dict()
            failures.append(failures_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deployment": deployment,
                "status": status,
                "devices": devices,
                "failures": failures,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.firmware_deployment_finished_data_deployment import (
            FirmwareDeploymentFinishedDataDeployment,  # noqa: PLC0415
        )
        from ..models.firmware_deployment_finished_data_devices import (
            FirmwareDeploymentFinishedDataDevices,  # noqa: PLC0415
        )
        from ..models.firmware_deployment_finished_data_failure import (
            FirmwareDeploymentFinishedDataFailure,  # noqa: PLC0415
        )

        d = dict(src_dict)
        deployment = FirmwareDeploymentFinishedDataDeployment.from_dict(
            d.pop("deployment")
        )

        status = check_firmware_deployment_finished_data_status(d.pop("status"))

        devices = FirmwareDeploymentFinishedDataDevices.from_dict(d.pop("devices"))

        failures = []
        _failures = d.pop("failures")
        for failures_item_data in _failures:
            failures_item = FirmwareDeploymentFinishedDataFailure.from_dict(
                failures_item_data
            )

            failures.append(failures_item)

        firmware_deployment_finished_data = cls(
            deployment=deployment,
            status=status,
            devices=devices,
            failures=failures,
        )

        firmware_deployment_finished_data.additional_properties = d
        return firmware_deployment_finished_data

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

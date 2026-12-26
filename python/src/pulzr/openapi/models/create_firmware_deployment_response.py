from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_firmware_deployment_response_status import (
    CreateFirmwareDeploymentResponseStatus,
    check_create_firmware_deployment_response_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_firmware_deployment_response_device import (
        CreateFirmwareDeploymentResponseDevice,
    )
    from ..models.create_firmware_deployment_response_estimate import (
        CreateFirmwareDeploymentResponseEstimate,
    )
    from ..models.create_firmware_deployment_response_params import (
        CreateFirmwareDeploymentResponseParams,
    )
    from ..models.create_firmware_deployment_response_progress import (
        CreateFirmwareDeploymentResponseProgress,
    )


T = TypeVar("T", bound="CreateFirmwareDeploymentResponse")


@_attrs_define
class CreateFirmwareDeploymentResponse:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        status (CreateFirmwareDeploymentResponseStatus | Unset):
        image_id (str | Unset):
        device_type_id (None | str | Unset): The image's device type.
        application_id (str | Unset):
        device_profile_id (str | Unset):
        region (None | str | Unset):
        params (CreateFirmwareDeploymentResponseParams | Unset):
        estimate (CreateFirmwareDeploymentResponseEstimate | None | Unset): Null for a region without a payload table
            here (AS923, AU915).
        lns_job (None | str | Unset):
        error (None | str | Unset):
        created_by (str | Unset):
        created_at (str | Unset):
        started_by (None | str | Unset):
        started_at (None | str | Unset):
        finished_at (None | str | Unset):
        canceled_at (None | str | Unset):
        synced_at (None | str | Unset):
        progress (CreateFirmwareDeploymentResponseProgress | Unset):
        devices (list[CreateFirmwareDeploymentResponseDevice] | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    status: CreateFirmwareDeploymentResponseStatus | Unset = UNSET
    image_id: str | Unset = UNSET
    device_type_id: None | str | Unset = UNSET
    application_id: str | Unset = UNSET
    device_profile_id: str | Unset = UNSET
    region: None | str | Unset = UNSET
    params: CreateFirmwareDeploymentResponseParams | Unset = UNSET
    estimate: CreateFirmwareDeploymentResponseEstimate | None | Unset = UNSET
    lns_job: None | str | Unset = UNSET
    error: None | str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: str | Unset = UNSET
    started_by: None | str | Unset = UNSET
    started_at: None | str | Unset = UNSET
    finished_at: None | str | Unset = UNSET
    canceled_at: None | str | Unset = UNSET
    synced_at: None | str | Unset = UNSET
    progress: CreateFirmwareDeploymentResponseProgress | Unset = UNSET
    devices: list[CreateFirmwareDeploymentResponseDevice] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_firmware_deployment_response_estimate import (
            CreateFirmwareDeploymentResponseEstimate,  # noqa: PLC0415
        )

        id = self.id

        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        image_id = self.image_id

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = self.device_type_id

        application_id = self.application_id

        device_profile_id = self.device_profile_id

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        estimate: dict[str, Any] | None | Unset
        if isinstance(self.estimate, Unset):
            estimate = UNSET
        elif isinstance(self.estimate, CreateFirmwareDeploymentResponseEstimate):
            estimate = self.estimate.to_dict()
        else:
            estimate = self.estimate

        lns_job: None | str | Unset
        if isinstance(self.lns_job, Unset):
            lns_job = UNSET
        else:
            lns_job = self.lns_job

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        created_by = self.created_by

        created_at = self.created_at

        started_by: None | str | Unset
        if isinstance(self.started_by, Unset):
            started_by = UNSET
        else:
            started_by = self.started_by

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        else:
            started_at = self.started_at

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = self.finished_at

        canceled_at: None | str | Unset
        if isinstance(self.canceled_at, Unset):
            canceled_at = UNSET
        else:
            canceled_at = self.canceled_at

        synced_at: None | str | Unset
        if isinstance(self.synced_at, Unset):
            synced_at = UNSET
        else:
            synced_at = self.synced_at

        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()

        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if image_id is not UNSET:
            field_dict["imageId"] = image_id
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if device_profile_id is not UNSET:
            field_dict["deviceProfileId"] = device_profile_id
        if region is not UNSET:
            field_dict["region"] = region
        if params is not UNSET:
            field_dict["params"] = params
        if estimate is not UNSET:
            field_dict["estimate"] = estimate
        if lns_job is not UNSET:
            field_dict["lnsJob"] = lns_job
        if error is not UNSET:
            field_dict["error"] = error
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if started_by is not UNSET:
            field_dict["startedBy"] = started_by
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if canceled_at is not UNSET:
            field_dict["canceledAt"] = canceled_at
        if synced_at is not UNSET:
            field_dict["syncedAt"] = synced_at
        if progress is not UNSET:
            field_dict["progress"] = progress
        if devices is not UNSET:
            field_dict["devices"] = devices

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_firmware_deployment_response_device import (
            CreateFirmwareDeploymentResponseDevice,  # noqa: PLC0415
        )
        from ..models.create_firmware_deployment_response_estimate import (
            CreateFirmwareDeploymentResponseEstimate,  # noqa: PLC0415
        )
        from ..models.create_firmware_deployment_response_params import (
            CreateFirmwareDeploymentResponseParams,  # noqa: PLC0415
        )
        from ..models.create_firmware_deployment_response_progress import (
            CreateFirmwareDeploymentResponseProgress,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: CreateFirmwareDeploymentResponseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_create_firmware_deployment_response_status(_status)

        image_id = d.pop("imageId", UNSET)

        def _parse_device_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        application_id = d.pop("applicationId", UNSET)

        device_profile_id = d.pop("deviceProfileId", UNSET)

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        _params = d.pop("params", UNSET)
        params: CreateFirmwareDeploymentResponseParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = CreateFirmwareDeploymentResponseParams.from_dict(_params)

        def _parse_estimate(
            data: object,
        ) -> CreateFirmwareDeploymentResponseEstimate | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                estimate_type_0 = CreateFirmwareDeploymentResponseEstimate.from_dict(
                    data
                )

                return estimate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateFirmwareDeploymentResponseEstimate | None | Unset, data)

        estimate = _parse_estimate(d.pop("estimate", UNSET))

        def _parse_lns_job(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lns_job = _parse_lns_job(d.pop("lnsJob", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        created_by = d.pop("createdBy", UNSET)

        created_at = d.pop("createdAt", UNSET)

        def _parse_started_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        started_by = _parse_started_by(d.pop("startedBy", UNSET))

        def _parse_started_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))

        def _parse_finished_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finished_at = _parse_finished_at(d.pop("finishedAt", UNSET))

        def _parse_canceled_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        canceled_at = _parse_canceled_at(d.pop("canceledAt", UNSET))

        def _parse_synced_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        synced_at = _parse_synced_at(d.pop("syncedAt", UNSET))

        _progress = d.pop("progress", UNSET)
        progress: CreateFirmwareDeploymentResponseProgress | Unset
        if isinstance(_progress, Unset):
            progress = UNSET
        else:
            progress = CreateFirmwareDeploymentResponseProgress.from_dict(_progress)

        _devices = d.pop("devices", UNSET)
        devices: list[CreateFirmwareDeploymentResponseDevice] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = CreateFirmwareDeploymentResponseDevice.from_dict(
                    devices_item_data
                )

                devices.append(devices_item)

        create_firmware_deployment_response = cls(
            id=id,
            name=name,
            status=status,
            image_id=image_id,
            device_type_id=device_type_id,
            application_id=application_id,
            device_profile_id=device_profile_id,
            region=region,
            params=params,
            estimate=estimate,
            lns_job=lns_job,
            error=error,
            created_by=created_by,
            created_at=created_at,
            started_by=started_by,
            started_at=started_at,
            finished_at=finished_at,
            canceled_at=canceled_at,
            synced_at=synced_at,
            progress=progress,
            devices=devices,
        )

        create_firmware_deployment_response.additional_properties = d
        return create_firmware_deployment_response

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

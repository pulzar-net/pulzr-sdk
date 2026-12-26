from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_firmware_deployment_request_group_type import (
    CreateFirmwareDeploymentRequestGroupType,
    check_create_firmware_deployment_request_group_type,
)
from ..models.create_firmware_deployment_request_request_status import (
    CreateFirmwareDeploymentRequestRequestStatus,
    check_create_firmware_deployment_request_request_status,
)
from ..models.create_firmware_deployment_request_scheduling_type import (
    CreateFirmwareDeploymentRequestSchedulingType,
    check_create_firmware_deployment_request_scheduling_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_firmware_deployment_request_complete_tags import (
        CreateFirmwareDeploymentRequestCompleteTags,
    )
    from ..models.create_firmware_deployment_request_tags import (
        CreateFirmwareDeploymentRequestTags,
    )


T = TypeVar("T", bound="CreateFirmwareDeploymentRequest")


@_attrs_define
class CreateFirmwareDeploymentRequest:
    """
    Attributes:
        image_id (str):
        name (str | Unset): Typed back to start it; unique in the organization.
        dev_euis (list[str] | Unset):
        device_type_id (str | Unset):
        application_id (str | Unset):
        tags (CreateFirmwareDeploymentRequestTags | Unset):
        group_type (CreateFirmwareDeploymentRequestGroupType | Unset):  Default: 'C'.
        dr (int | Unset): Defaults to the region's RX2 data rate.
        frequency (int | Unset): Hz. Defaults to the region's RX2 frequency.
        ping_slot_periodicity (int | Unset):  Default: 4.
        scheduling_type (CreateFirmwareDeploymentRequestSchedulingType | Unset):  Default: 'delay'.
        redundancy_percent (int | Unset):  Default: 10.
        fragment_size (int | Unset): Omit to use the largest the DR carries.
        unicast_max_retries (int | Unset):  Default: 1.
        request_status (CreateFirmwareDeploymentRequestRequestStatus | Unset):  Default: 'after_session_timeout'.
        descriptor (str | Unset): TS004 descriptor, 4 bytes as hex.
        complete_tags (CreateFirmwareDeploymentRequestCompleteTags | Unset): Set on each device that takes the image.
        gateway_ids (list[str] | Unset): Gateways to transmit through; the organization's own.
    """

    image_id: str
    name: str | Unset = UNSET
    dev_euis: list[str] | Unset = UNSET
    device_type_id: str | Unset = UNSET
    application_id: str | Unset = UNSET
    tags: CreateFirmwareDeploymentRequestTags | Unset = UNSET
    group_type: CreateFirmwareDeploymentRequestGroupType | Unset = "C"
    dr: int | Unset = UNSET
    frequency: int | Unset = UNSET
    ping_slot_periodicity: int | Unset = 4
    scheduling_type: CreateFirmwareDeploymentRequestSchedulingType | Unset = "delay"
    redundancy_percent: int | Unset = 10
    fragment_size: int | Unset = UNSET
    unicast_max_retries: int | Unset = 1
    request_status: CreateFirmwareDeploymentRequestRequestStatus | Unset = (
        "after_session_timeout"
    )
    descriptor: str | Unset = UNSET
    complete_tags: CreateFirmwareDeploymentRequestCompleteTags | Unset = UNSET
    gateway_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        image_id = self.image_id

        name = self.name

        dev_euis: list[str] | Unset = UNSET
        if not isinstance(self.dev_euis, Unset):
            dev_euis = self.dev_euis

        device_type_id = self.device_type_id

        application_id = self.application_id

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        group_type: str | Unset = UNSET
        if not isinstance(self.group_type, Unset):
            group_type = self.group_type

        dr = self.dr

        frequency = self.frequency

        ping_slot_periodicity = self.ping_slot_periodicity

        scheduling_type: str | Unset = UNSET
        if not isinstance(self.scheduling_type, Unset):
            scheduling_type = self.scheduling_type

        redundancy_percent = self.redundancy_percent

        fragment_size = self.fragment_size

        unicast_max_retries = self.unicast_max_retries

        request_status: str | Unset = UNSET
        if not isinstance(self.request_status, Unset):
            request_status = self.request_status

        descriptor = self.descriptor

        complete_tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.complete_tags, Unset):
            complete_tags = self.complete_tags.to_dict()

        gateway_ids: list[str] | Unset = UNSET
        if not isinstance(self.gateway_ids, Unset):
            gateway_ids = self.gateway_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "imageId": image_id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if dev_euis is not UNSET:
            field_dict["devEuis"] = dev_euis
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if tags is not UNSET:
            field_dict["tags"] = tags
        if group_type is not UNSET:
            field_dict["groupType"] = group_type
        if dr is not UNSET:
            field_dict["dr"] = dr
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if ping_slot_periodicity is not UNSET:
            field_dict["pingSlotPeriodicity"] = ping_slot_periodicity
        if scheduling_type is not UNSET:
            field_dict["schedulingType"] = scheduling_type
        if redundancy_percent is not UNSET:
            field_dict["redundancyPercent"] = redundancy_percent
        if fragment_size is not UNSET:
            field_dict["fragmentSize"] = fragment_size
        if unicast_max_retries is not UNSET:
            field_dict["unicastMaxRetries"] = unicast_max_retries
        if request_status is not UNSET:
            field_dict["requestStatus"] = request_status
        if descriptor is not UNSET:
            field_dict["descriptor"] = descriptor
        if complete_tags is not UNSET:
            field_dict["completeTags"] = complete_tags
        if gateway_ids is not UNSET:
            field_dict["gatewayIds"] = gateway_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_firmware_deployment_request_complete_tags import (
            CreateFirmwareDeploymentRequestCompleteTags,  # noqa: PLC0415
        )
        from ..models.create_firmware_deployment_request_tags import (
            CreateFirmwareDeploymentRequestTags,  # noqa: PLC0415
        )

        d = dict(src_dict)
        image_id = d.pop("imageId")

        name = d.pop("name", UNSET)

        dev_euis = cast(list[str], d.pop("devEuis", UNSET))

        device_type_id = d.pop("deviceTypeId", UNSET)

        application_id = d.pop("applicationId", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: CreateFirmwareDeploymentRequestTags | Unset
        if isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = CreateFirmwareDeploymentRequestTags.from_dict(_tags)

        _group_type = d.pop("groupType", UNSET)
        group_type: CreateFirmwareDeploymentRequestGroupType | Unset
        if isinstance(_group_type, Unset):
            group_type = UNSET
        else:
            group_type = check_create_firmware_deployment_request_group_type(
                _group_type
            )

        dr = d.pop("dr", UNSET)

        frequency = d.pop("frequency", UNSET)

        ping_slot_periodicity = d.pop("pingSlotPeriodicity", UNSET)

        _scheduling_type = d.pop("schedulingType", UNSET)
        scheduling_type: CreateFirmwareDeploymentRequestSchedulingType | Unset
        if isinstance(_scheduling_type, Unset):
            scheduling_type = UNSET
        else:
            scheduling_type = check_create_firmware_deployment_request_scheduling_type(
                _scheduling_type
            )

        redundancy_percent = d.pop("redundancyPercent", UNSET)

        fragment_size = d.pop("fragmentSize", UNSET)

        unicast_max_retries = d.pop("unicastMaxRetries", UNSET)

        _request_status = d.pop("requestStatus", UNSET)
        request_status: CreateFirmwareDeploymentRequestRequestStatus | Unset
        if isinstance(_request_status, Unset):
            request_status = UNSET
        else:
            request_status = check_create_firmware_deployment_request_request_status(
                _request_status
            )

        descriptor = d.pop("descriptor", UNSET)

        _complete_tags = d.pop("completeTags", UNSET)
        complete_tags: CreateFirmwareDeploymentRequestCompleteTags | Unset
        if isinstance(_complete_tags, Unset):
            complete_tags = UNSET
        else:
            complete_tags = CreateFirmwareDeploymentRequestCompleteTags.from_dict(
                _complete_tags
            )

        gateway_ids = cast(list[str], d.pop("gatewayIds", UNSET))

        create_firmware_deployment_request = cls(
            image_id=image_id,
            name=name,
            dev_euis=dev_euis,
            device_type_id=device_type_id,
            application_id=application_id,
            tags=tags,
            group_type=group_type,
            dr=dr,
            frequency=frequency,
            ping_slot_periodicity=ping_slot_periodicity,
            scheduling_type=scheduling_type,
            redundancy_percent=redundancy_percent,
            fragment_size=fragment_size,
            unicast_max_retries=unicast_max_retries,
            request_status=request_status,
            descriptor=descriptor,
            complete_tags=complete_tags,
            gateway_ids=gateway_ids,
        )

        create_firmware_deployment_request.additional_properties = d
        return create_firmware_deployment_request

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

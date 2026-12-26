from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_multicast_group_response_group_type import (
    CreateMulticastGroupResponseGroupType,
    check_create_multicast_group_response_group_type,
)
from ..models.create_multicast_group_response_scheduling_type import (
    CreateMulticastGroupResponseSchedulingType,
    check_create_multicast_group_response_scheduling_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateMulticastGroupResponse")


@_attrs_define
class CreateMulticastGroupResponse:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        application_id (str | Unset):
        region (str | Unset):
        group_type (CreateMulticastGroupResponseGroupType | Unset):
        dr (int | Unset):
        frequency (int | Unset):
        mc_addr (str | Unset):
        f_cnt (int | Unset):
        ping_slot_periodicity (int | Unset):
        scheduling_type (CreateMulticastGroupResponseSchedulingType | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    application_id: str | Unset = UNSET
    region: str | Unset = UNSET
    group_type: CreateMulticastGroupResponseGroupType | Unset = UNSET
    dr: int | Unset = UNSET
    frequency: int | Unset = UNSET
    mc_addr: str | Unset = UNSET
    f_cnt: int | Unset = UNSET
    ping_slot_periodicity: int | Unset = UNSET
    scheduling_type: CreateMulticastGroupResponseSchedulingType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        application_id = self.application_id

        region = self.region

        group_type: str | Unset = UNSET
        if not isinstance(self.group_type, Unset):
            group_type = self.group_type

        dr = self.dr

        frequency = self.frequency

        mc_addr = self.mc_addr

        f_cnt = self.f_cnt

        ping_slot_periodicity = self.ping_slot_periodicity

        scheduling_type: str | Unset = UNSET
        if not isinstance(self.scheduling_type, Unset):
            scheduling_type = self.scheduling_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if region is not UNSET:
            field_dict["region"] = region
        if group_type is not UNSET:
            field_dict["groupType"] = group_type
        if dr is not UNSET:
            field_dict["dr"] = dr
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if mc_addr is not UNSET:
            field_dict["mcAddr"] = mc_addr
        if f_cnt is not UNSET:
            field_dict["fCnt"] = f_cnt
        if ping_slot_periodicity is not UNSET:
            field_dict["pingSlotPeriodicity"] = ping_slot_periodicity
        if scheduling_type is not UNSET:
            field_dict["schedulingType"] = scheduling_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        application_id = d.pop("applicationId", UNSET)

        region = d.pop("region", UNSET)

        _group_type = d.pop("groupType", UNSET)
        group_type: CreateMulticastGroupResponseGroupType | Unset
        if isinstance(_group_type, Unset):
            group_type = UNSET
        else:
            group_type = check_create_multicast_group_response_group_type(_group_type)

        dr = d.pop("dr", UNSET)

        frequency = d.pop("frequency", UNSET)

        mc_addr = d.pop("mcAddr", UNSET)

        f_cnt = d.pop("fCnt", UNSET)

        ping_slot_periodicity = d.pop("pingSlotPeriodicity", UNSET)

        _scheduling_type = d.pop("schedulingType", UNSET)
        scheduling_type: CreateMulticastGroupResponseSchedulingType | Unset
        if isinstance(_scheduling_type, Unset):
            scheduling_type = UNSET
        else:
            scheduling_type = check_create_multicast_group_response_scheduling_type(
                _scheduling_type
            )

        create_multicast_group_response = cls(
            id=id,
            name=name,
            application_id=application_id,
            region=region,
            group_type=group_type,
            dr=dr,
            frequency=frequency,
            mc_addr=mc_addr,
            f_cnt=f_cnt,
            ping_slot_periodicity=ping_slot_periodicity,
            scheduling_type=scheduling_type,
        )

        create_multicast_group_response.additional_properties = d
        return create_multicast_group_response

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

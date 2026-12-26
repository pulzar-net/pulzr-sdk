from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_multicast_group_request_group_type import (
    CreateMulticastGroupRequestGroupType,
    check_create_multicast_group_request_group_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateMulticastGroupRequest")


@_attrs_define
class CreateMulticastGroupRequest:
    """
    Attributes:
        name (str):
        application_id (str):
        region (str):
        group_type (CreateMulticastGroupRequestGroupType | Unset):
        dr (int | Unset):
        frequency (int | Unset):
        ping_slot_periodicity (int | Unset):
        scheduling_type (str | Unset):
        mc_addr (str | Unset):
        mc_nwk_s_key (str | Unset):
        mc_app_s_key (str | Unset):
    """

    name: str
    application_id: str
    region: str
    group_type: CreateMulticastGroupRequestGroupType | Unset = UNSET
    dr: int | Unset = UNSET
    frequency: int | Unset = UNSET
    ping_slot_periodicity: int | Unset = UNSET
    scheduling_type: str | Unset = UNSET
    mc_addr: str | Unset = UNSET
    mc_nwk_s_key: str | Unset = UNSET
    mc_app_s_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        application_id = self.application_id

        region = self.region

        group_type: str | Unset = UNSET
        if not isinstance(self.group_type, Unset):
            group_type = self.group_type

        dr = self.dr

        frequency = self.frequency

        ping_slot_periodicity = self.ping_slot_periodicity

        scheduling_type = self.scheduling_type

        mc_addr = self.mc_addr

        mc_nwk_s_key = self.mc_nwk_s_key

        mc_app_s_key = self.mc_app_s_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "applicationId": application_id,
                "region": region,
            }
        )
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
        if mc_addr is not UNSET:
            field_dict["mcAddr"] = mc_addr
        if mc_nwk_s_key is not UNSET:
            field_dict["mcNwkSKey"] = mc_nwk_s_key
        if mc_app_s_key is not UNSET:
            field_dict["mcAppSKey"] = mc_app_s_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        application_id = d.pop("applicationId")

        region = d.pop("region")

        _group_type = d.pop("groupType", UNSET)
        group_type: CreateMulticastGroupRequestGroupType | Unset
        if isinstance(_group_type, Unset):
            group_type = UNSET
        else:
            group_type = check_create_multicast_group_request_group_type(_group_type)

        dr = d.pop("dr", UNSET)

        frequency = d.pop("frequency", UNSET)

        ping_slot_periodicity = d.pop("pingSlotPeriodicity", UNSET)

        scheduling_type = d.pop("schedulingType", UNSET)

        mc_addr = d.pop("mcAddr", UNSET)

        mc_nwk_s_key = d.pop("mcNwkSKey", UNSET)

        mc_app_s_key = d.pop("mcAppSKey", UNSET)

        create_multicast_group_request = cls(
            name=name,
            application_id=application_id,
            region=region,
            group_type=group_type,
            dr=dr,
            frequency=frequency,
            ping_slot_periodicity=ping_slot_periodicity,
            scheduling_type=scheduling_type,
            mc_addr=mc_addr,
            mc_nwk_s_key=mc_nwk_s_key,
            mc_app_s_key=mc_app_s_key,
        )

        create_multicast_group_request.additional_properties = d
        return create_multicast_group_request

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

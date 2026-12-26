from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.apply_device_config_response_via import (
    ApplyDeviceConfigResponseVia,
    check_apply_device_config_response_via,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.apply_device_config_response_result_item import (
        ApplyDeviceConfigResponseResultItem,
    )


T = TypeVar("T", bound="ApplyDeviceConfigResponse")


@_attrs_define
class ApplyDeviceConfigResponse:
    """
    Attributes:
        result (list[ApplyDeviceConfigResponseResultItem]): Relay statuses for `bleGateway`; sent commands for
            `lorawan`.
        via (ApplyDeviceConfigResponseVia | Unset):
        not_delivered (list[str] | Unset): Recorded settings this way cannot carry.
    """

    result: list[ApplyDeviceConfigResponseResultItem]
    via: ApplyDeviceConfigResponseVia | Unset = UNSET
    not_delivered: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        via: str | Unset = UNSET
        if not isinstance(self.via, Unset):
            via = self.via

        not_delivered: list[str] | Unset = UNSET
        if not isinstance(self.not_delivered, Unset):
            not_delivered = self.not_delivered

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
            }
        )
        if via is not UNSET:
            field_dict["via"] = via
        if not_delivered is not UNSET:
            field_dict["notDelivered"] = not_delivered

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.apply_device_config_response_result_item import (
            ApplyDeviceConfigResponseResultItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ApplyDeviceConfigResponseResultItem.from_dict(
                result_item_data
            )

            result.append(result_item)

        _via = d.pop("via", UNSET)
        via: ApplyDeviceConfigResponseVia | Unset
        if isinstance(_via, Unset):
            via = UNSET
        else:
            via = check_apply_device_config_response_via(_via)

        not_delivered = cast(list[str], d.pop("notDelivered", UNSET))

        apply_device_config_response = cls(
            result=result,
            via=via,
            not_delivered=not_delivered,
        )

        apply_device_config_response.additional_properties = d
        return apply_device_config_response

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

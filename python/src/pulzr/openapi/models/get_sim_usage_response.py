from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_sim_usage_response_result_item import (
        GetSimUsageResponseResultItem,
    )


T = TypeVar("T", bound="GetSimUsageResponse")


@_attrs_define
class GetSimUsageResponse:
    """
    Attributes:
        result (list[GetSimUsageResponseResultItem]):
        recording_since (datetime.date | None | Unset):
    """

    result: list[GetSimUsageResponseResultItem]
    recording_since: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        recording_since: None | str | Unset
        if isinstance(self.recording_since, Unset):
            recording_since = UNSET
        elif isinstance(self.recording_since, datetime.date):
            recording_since = self.recording_since.isoformat()
        else:
            recording_since = self.recording_since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
            }
        )
        if recording_since is not UNSET:
            field_dict["recordingSince"] = recording_since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_sim_usage_response_result_item import (
            GetSimUsageResponseResultItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = GetSimUsageResponseResultItem.from_dict(result_item_data)

            result.append(result_item)

        def _parse_recording_since(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                recording_since_type_0 = datetime.date.fromisoformat(data)

                return recording_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        recording_since = _parse_recording_since(d.pop("recordingSince", UNSET))

        get_sim_usage_response = cls(
            result=result,
            recording_since=recording_since,
        )

        get_sim_usage_response.additional_properties = d
        return get_sim_usage_response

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

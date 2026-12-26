from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.codec_repair_failure import CodecRepairFailure


T = TypeVar("T", bound="CodecRepair")


@_attrs_define
class CodecRepair:
    """
    Attributes:
        source (str):
        failures (list[CodecRepairFailure]):
        device_type_id (UUID | Unset): The type whose codec this is. Refused when the org may only use it.
    """

    source: str
    failures: list[CodecRepairFailure]
    device_type_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        failures = []
        for failures_item_data in self.failures:
            failures_item = failures_item_data.to_dict()
            failures.append(failures_item)

        device_type_id: str | Unset = UNSET
        if not isinstance(self.device_type_id, Unset):
            device_type_id = str(self.device_type_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "failures": failures,
            }
        )
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.codec_repair_failure import CodecRepairFailure  # noqa: PLC0415

        d = dict(src_dict)
        source = d.pop("source")

        failures = []
        _failures = d.pop("failures")
        for failures_item_data in _failures:
            failures_item = CodecRepairFailure.from_dict(failures_item_data)

            failures.append(failures_item)

        _device_type_id = d.pop("deviceTypeId", UNSET)
        device_type_id: UUID | Unset
        if isinstance(_device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = UUID(_device_type_id)

        codec_repair = cls(
            source=source,
            failures=failures,
            device_type_id=device_type_id,
        )

        codec_repair.additional_properties = d
        return codec_repair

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

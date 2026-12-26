from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WithdrawnEntry")


@_attrs_define
class WithdrawnEntry:
    """
    Attributes:
        id (UUID):
        dev_eui (str):
        status (Literal['withdrawn']):
    """

    id: UUID
    dev_eui: str
    status: Literal["withdrawn"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        dev_eui = self.dev_eui

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "devEui": dev_eui,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        dev_eui = d.pop("devEui")

        status = cast(Literal["withdrawn"], d.pop("status"))
        if status != "withdrawn":
            raise ValueError(f"status must match const 'withdrawn', got '{status}'")

        withdrawn_entry = cls(
            id=id,
            dev_eui=dev_eui,
            status=status,
        )

        withdrawn_entry.additional_properties = d
        return withdrawn_entry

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

from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Deployment")


@_attrs_define
class Deployment:
    """
    Attributes:
        deployed (bool):
        commit (str):
        short_oid (str):
        runtime (Literal['ble'] | Unset): Present for a BLE type.
    """

    deployed: bool
    commit: str
    short_oid: str
    runtime: Literal["ble"] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployed = self.deployed

        commit = self.commit

        short_oid = self.short_oid

        runtime = self.runtime

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deployed": deployed,
                "commit": commit,
                "shortOid": short_oid,
            }
        )
        if runtime is not UNSET:
            field_dict["runtime"] = runtime

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deployed = d.pop("deployed")

        commit = d.pop("commit")

        short_oid = d.pop("shortOid")

        runtime = cast(Literal["ble"] | Unset, d.pop("runtime", UNSET))
        if runtime != "ble" and not isinstance(runtime, Unset):
            raise ValueError(f"runtime must match const 'ble', got '{runtime}'")

        deployment = cls(
            deployed=deployed,
            commit=commit,
            short_oid=short_oid,
            runtime=runtime,
        )

        deployment.additional_properties = d
        return deployment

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

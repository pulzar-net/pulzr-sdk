from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_gateway_sim_response_sim import GetGatewaySimResponseSim
    from ..models.get_gateway_sim_response_usage import GetGatewaySimResponseUsage


T = TypeVar("T", bound="GetGatewaySimResponse")


@_attrs_define
class GetGatewaySimResponse:
    """
    Attributes:
        iccid (str | Unset):
        sim (GetGatewaySimResponseSim | Unset):
        usage (GetGatewaySimResponseUsage | Unset):
    """

    iccid: str | Unset = UNSET
    sim: GetGatewaySimResponseSim | Unset = UNSET
    usage: GetGatewaySimResponseUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        iccid = self.iccid

        sim: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sim, Unset):
            sim = self.sim.to_dict()

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if iccid is not UNSET:
            field_dict["iccid"] = iccid
        if sim is not UNSET:
            field_dict["sim"] = sim
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_sim_response_sim import GetGatewaySimResponseSim  # noqa: PLC0415
        from ..models.get_gateway_sim_response_usage import GetGatewaySimResponseUsage  # noqa: PLC0415

        d = dict(src_dict)
        iccid = d.pop("iccid", UNSET)

        _sim = d.pop("sim", UNSET)
        sim: GetGatewaySimResponseSim | Unset
        if isinstance(_sim, Unset):
            sim = UNSET
        else:
            sim = GetGatewaySimResponseSim.from_dict(_sim)

        _usage = d.pop("usage", UNSET)
        usage: GetGatewaySimResponseUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = GetGatewaySimResponseUsage.from_dict(_usage)

        get_gateway_sim_response = cls(
            iccid=iccid,
            sim=sim,
            usage=usage,
        )

        get_gateway_sim_response.additional_properties = d
        return get_gateway_sim_response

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

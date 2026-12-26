from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.call_gateway_mcp_tool_request_arguments import (
        CallGatewayMcpToolRequestArguments,
    )


T = TypeVar("T", bound="CallGatewayMcpToolRequest")


@_attrs_define
class CallGatewayMcpToolRequest:
    """
    Attributes:
        name (str):
        arguments (CallGatewayMcpToolRequestArguments | Unset):
    """

    name: str
    arguments: CallGatewayMcpToolRequestArguments | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        arguments: dict[str, Any] | Unset = UNSET
        if not isinstance(self.arguments, Unset):
            arguments = self.arguments.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if arguments is not UNSET:
            field_dict["arguments"] = arguments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.call_gateway_mcp_tool_request_arguments import (
            CallGatewayMcpToolRequestArguments,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name")

        _arguments = d.pop("arguments", UNSET)
        arguments: CallGatewayMcpToolRequestArguments | Unset
        if isinstance(_arguments, Unset):
            arguments = UNSET
        else:
            arguments = CallGatewayMcpToolRequestArguments.from_dict(_arguments)

        call_gateway_mcp_tool_request = cls(
            name=name,
            arguments=arguments,
        )

        call_gateway_mcp_tool_request.additional_properties = d
        return call_gateway_mcp_tool_request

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

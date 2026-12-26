from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gateway_mcp_tools_tools_item import GatewayMcpToolsToolsItem


T = TypeVar("T", bound="GatewayMcpTools")


@_attrs_define
class GatewayMcpTools:
    """
    Attributes:
        gateway_id (str):
        tools (list[GatewayMcpToolsToolsItem]): The gateway MCP server's tools this caller may use.
    """

    gateway_id: str
    tools: list[GatewayMcpToolsToolsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        tools = []
        for tools_item_data in self.tools:
            tools_item = tools_item_data.to_dict()
            tools.append(tools_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gatewayId": gateway_id,
                "tools": tools,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_mcp_tools_tools_item import GatewayMcpToolsToolsItem  # noqa: PLC0415

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId")

        tools = []
        _tools = d.pop("tools")
        for tools_item_data in _tools:
            tools_item = GatewayMcpToolsToolsItem.from_dict(tools_item_data)

            tools.append(tools_item)

        gateway_mcp_tools = cls(
            gateway_id=gateway_id,
            tools=tools,
        )

        gateway_mcp_tools.additional_properties = d
        return gateway_mcp_tools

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

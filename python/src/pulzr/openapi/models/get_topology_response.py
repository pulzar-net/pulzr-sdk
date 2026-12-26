from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_topology_response_changes_item import (
        GetTopologyResponseChangesItem,
    )
    from ..models.get_topology_response_edge import GetTopologyResponseEdge
    from ..models.get_topology_response_node import GetTopologyResponseNode
    from ..models.get_topology_response_scope import GetTopologyResponseScope


T = TypeVar("T", bound="GetTopologyResponse")


@_attrs_define
class GetTopologyResponse:
    """
    Attributes:
        nodes (list[GetTopologyResponseNode]):
        edges (list[GetTopologyResponseEdge]):
        scope (GetTopologyResponseScope | Unset):
        changes (list[GetTopologyResponseChangesItem] | Unset): The newest edges added, removed or changed (a move of
            the best gateway), for a gateway, a device or the whole organization; not for a box.
        truncated (bool | Unset):
    """

    nodes: list[GetTopologyResponseNode]
    edges: list[GetTopologyResponseEdge]
    scope: GetTopologyResponseScope | Unset = UNSET
    changes: list[GetTopologyResponseChangesItem] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nodes = []
        for nodes_item_data in self.nodes:
            nodes_item = nodes_item_data.to_dict()
            nodes.append(nodes_item)

        edges = []
        for edges_item_data in self.edges:
            edges_item = edges_item_data.to_dict()
            edges.append(edges_item)

        scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.to_dict()

        changes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.changes, Unset):
            changes = []
            for changes_item_data in self.changes:
                changes_item = changes_item_data.to_dict()
                changes.append(changes_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "nodes": nodes,
                "edges": edges,
            }
        )
        if scope is not UNSET:
            field_dict["scope"] = scope
        if changes is not UNSET:
            field_dict["changes"] = changes
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_topology_response_changes_item import (
            GetTopologyResponseChangesItem,  # noqa: PLC0415
        )
        from ..models.get_topology_response_edge import GetTopologyResponseEdge  # noqa: PLC0415
        from ..models.get_topology_response_node import GetTopologyResponseNode  # noqa: PLC0415
        from ..models.get_topology_response_scope import GetTopologyResponseScope  # noqa: PLC0415

        d = dict(src_dict)
        nodes = []
        _nodes = d.pop("nodes")
        for nodes_item_data in _nodes:
            nodes_item = GetTopologyResponseNode.from_dict(nodes_item_data)

            nodes.append(nodes_item)

        edges = []
        _edges = d.pop("edges")
        for edges_item_data in _edges:
            edges_item = GetTopologyResponseEdge.from_dict(edges_item_data)

            edges.append(edges_item)

        _scope = d.pop("scope", UNSET)
        scope: GetTopologyResponseScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = GetTopologyResponseScope.from_dict(_scope)

        _changes = d.pop("changes", UNSET)
        changes: list[GetTopologyResponseChangesItem] | Unset = UNSET
        if _changes is not UNSET:
            changes = []
            for changes_item_data in _changes:
                changes_item = GetTopologyResponseChangesItem.from_dict(
                    changes_item_data
                )

                changes.append(changes_item)

        truncated = d.pop("truncated", UNSET)

        get_topology_response = cls(
            nodes=nodes,
            edges=edges,
            scope=scope,
            changes=changes,
            truncated=truncated,
        )

        get_topology_response.additional_properties = d
        return get_topology_response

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

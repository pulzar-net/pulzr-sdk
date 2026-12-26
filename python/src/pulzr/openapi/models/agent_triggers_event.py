from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_triggers_event_filter import AgentTriggersEventFilter


T = TypeVar("T", bound="AgentTriggersEvent")


@_attrs_define
class AgentTriggersEvent:
    """
    Attributes:
        type_ (str): Any event type but `agent.*`. A bare string is accepted for `{type}`.
        filter_ (AgentTriggersEventFilter | Unset): Dotted path into the envelope's `data` to a value or a list of
            values.
    """

    type_: str
    filter_: AgentTriggersEventFilter | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        filter_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filter_, Unset):
            filter_ = self.filter_.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_triggers_event_filter import AgentTriggersEventFilter  # noqa: PLC0415

        d = dict(src_dict)
        type_ = d.pop("type")

        _filter_ = d.pop("filter", UNSET)
        filter_: AgentTriggersEventFilter | Unset
        if isinstance(_filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = AgentTriggersEventFilter.from_dict(_filter_)

        agent_triggers_event = cls(
            type_=type_,
            filter_=filter_,
        )

        agent_triggers_event.additional_properties = d
        return agent_triggers_event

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.beacon_search_frame import BeaconSearchFrame
    from ..models.beacon_search_heard_item import BeaconSearchHeardItem
    from ..models.beacon_search_search import BeaconSearchSearch


T = TypeVar("T", bound="BeaconSearch")


@_attrs_define
class BeaconSearch:
    """
    Attributes:
        search (BeaconSearchSearch | None):
        heard (list[BeaconSearchHeardItem]):
        frames (list[BeaconSearchFrame]):
    """

    search: BeaconSearchSearch | None
    heard: list[BeaconSearchHeardItem]
    frames: list[BeaconSearchFrame]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.beacon_search_search import BeaconSearchSearch  # noqa: PLC0415

        search: dict[str, Any] | None
        if isinstance(self.search, BeaconSearchSearch):
            search = self.search.to_dict()
        else:
            search = self.search

        heard = []
        for heard_item_data in self.heard:
            heard_item = heard_item_data.to_dict()
            heard.append(heard_item)

        frames = []
        for frames_item_data in self.frames:
            frames_item = frames_item_data.to_dict()
            frames.append(frames_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "search": search,
                "heard": heard,
                "frames": frames,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beacon_search_frame import BeaconSearchFrame  # noqa: PLC0415
        from ..models.beacon_search_heard_item import BeaconSearchHeardItem  # noqa: PLC0415
        from ..models.beacon_search_search import BeaconSearchSearch  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_search(data: object) -> BeaconSearchSearch | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                search_type_0 = BeaconSearchSearch.from_dict(data)

                return search_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BeaconSearchSearch | None, data)

        search = _parse_search(d.pop("search"))

        heard = []
        _heard = d.pop("heard")
        for heard_item_data in _heard:
            heard_item = BeaconSearchHeardItem.from_dict(heard_item_data)

            heard.append(heard_item)

        frames = []
        _frames = d.pop("frames")
        for frames_item_data in _frames:
            frames_item = BeaconSearchFrame.from_dict(frames_item_data)

            frames.append(frames_item)

        beacon_search = cls(
            search=search,
            heard=heard,
            frames=frames,
        )

        beacon_search.additional_properties = d
        return beacon_search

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

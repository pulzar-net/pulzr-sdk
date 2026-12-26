from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.application_health_result_item import ApplicationHealthResultItem


T = TypeVar("T", bound="ApplicationHealth")


@_attrs_define
class ApplicationHealth:
    """
    Attributes:
        application_id (UUID):
        dashboard_id (None | str): The dashboard the application opens on.
        online (int):
        offline (int):
        result (list[ApplicationHealthResultItem]):
    """

    application_id: UUID
    dashboard_id: None | str
    online: int
    offline: int
    result: list[ApplicationHealthResultItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        application_id = str(self.application_id)

        dashboard_id: None | str
        dashboard_id = self.dashboard_id

        online = self.online

        offline = self.offline

        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "applicationId": application_id,
                "dashboardId": dashboard_id,
                "online": online,
                "offline": offline,
                "result": result,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application_health_result_item import ApplicationHealthResultItem  # noqa: PLC0415

        d = dict(src_dict)
        application_id = UUID(d.pop("applicationId"))

        def _parse_dashboard_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dashboard_id = _parse_dashboard_id(d.pop("dashboardId"))

        online = d.pop("online")

        offline = d.pop("offline")

        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ApplicationHealthResultItem.from_dict(result_item_data)

            result.append(result_item)

        application_health = cls(
            application_id=application_id,
            dashboard_id=dashboard_id,
            online=online,
            offline=offline,
            result=result,
        )

        application_health.additional_properties = d
        return application_health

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

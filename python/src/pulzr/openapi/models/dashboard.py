from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_spec import DashboardSpec


T = TypeVar("T", bound="Dashboard")


@_attrs_define
class Dashboard:
    """
    Attributes:
        id (UUID):
        name (str):
        spec (DashboardSpec): A dashboard document. The full schema is `GET /api/v1/dashboards/schema`.
        device_type_id (None | UUID): A per-device dashboard for this type.
        device_tag (None | str):
        created_by (str): Account id of the creator.
        updated_at (datetime.datetime):
        from_package (None | str | Unset): The name of the type's packaged dashboard this is a copy of. Set when it is
            created, with deviceTypeId; on the type's devices it stands in for that one.
        shared (bool | Unset): The organization's, seen by every member and changed by an org admin; false is its
            creator's own. A member's new dashboard is their own, and only an org admin sets this.
    """

    id: UUID
    name: str
    spec: DashboardSpec
    device_type_id: None | UUID
    device_tag: None | str
    created_by: str
    updated_at: datetime.datetime
    from_package: None | str | Unset = UNSET
    shared: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        spec = self.spec.to_dict()

        device_type_id: None | str
        if isinstance(self.device_type_id, UUID):
            device_type_id = str(self.device_type_id)
        else:
            device_type_id = self.device_type_id

        device_tag: None | str
        device_tag = self.device_tag

        created_by = self.created_by

        updated_at = self.updated_at.isoformat()

        from_package: None | str | Unset
        if isinstance(self.from_package, Unset):
            from_package = UNSET
        else:
            from_package = self.from_package

        shared = self.shared

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "spec": spec,
                "deviceTypeId": device_type_id,
                "deviceTag": device_tag,
                "createdBy": created_by,
                "updatedAt": updated_at,
            }
        )
        if from_package is not UNSET:
            field_dict["fromPackage"] = from_package
        if shared is not UNSET:
            field_dict["shared"] = shared

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_spec import DashboardSpec  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        spec = DashboardSpec.from_dict(d.pop("spec"))

        def _parse_device_type_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                device_type_id_type_0 = UUID(data)

                return device_type_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId"))

        def _parse_device_tag(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device_tag = _parse_device_tag(d.pop("deviceTag"))

        created_by = d.pop("createdBy")

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        def _parse_from_package(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_package = _parse_from_package(d.pop("fromPackage", UNSET))

        shared = d.pop("shared", UNSET)

        dashboard = cls(
            id=id,
            name=name,
            spec=spec,
            device_type_id=device_type_id,
            device_tag=device_tag,
            created_by=created_by,
            updated_at=updated_at,
            from_package=from_package,
            shared=shared,
        )

        dashboard.additional_properties = d
        return dashboard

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

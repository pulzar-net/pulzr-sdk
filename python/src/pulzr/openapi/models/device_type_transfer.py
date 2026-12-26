from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_type_transfer_github_type_0 import (
    DeviceTypeTransferGithubType0,
    check_device_type_transfer_github_type_0,
)

if TYPE_CHECKING:
    from ..models.device_type_transfer_grants_item import DeviceTypeTransferGrantsItem
    from ..models.device_type_transfer_owner import DeviceTypeTransferOwner
    from ..models.device_type_transfer_previous_owner import (
        DeviceTypeTransferPreviousOwner,
    )


T = TypeVar("T", bound="DeviceTypeTransfer")


@_attrs_define
class DeviceTypeTransfer:
    """
    Attributes:
        id (UUID):
        name (str):
        owner (DeviceTypeTransferOwner):
        previous_owner (DeviceTypeTransferPreviousOwner):
        github (DeviceTypeTransferGithubType0 | None): What became of the type's GitHub link, or null when it had none.
        grants (list[DeviceTypeTransferGrantsItem]): The grants as they now stand, shaped as `DeviceTypeGrantList`'s
            result.
    """

    id: UUID
    name: str
    owner: DeviceTypeTransferOwner
    previous_owner: DeviceTypeTransferPreviousOwner
    github: DeviceTypeTransferGithubType0 | None
    grants: list[DeviceTypeTransferGrantsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        owner = self.owner.to_dict()

        previous_owner = self.previous_owner.to_dict()

        github: None | str
        if isinstance(self.github, str):
            github = self.github
        else:
            github = self.github

        grants = []
        for grants_item_data in self.grants:
            grants_item = grants_item_data.to_dict()
            grants.append(grants_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "owner": owner,
                "previousOwner": previous_owner,
                "github": github,
                "grants": grants,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_type_transfer_grants_item import (
            DeviceTypeTransferGrantsItem,  # noqa: PLC0415
        )
        from ..models.device_type_transfer_owner import DeviceTypeTransferOwner  # noqa: PLC0415
        from ..models.device_type_transfer_previous_owner import (
            DeviceTypeTransferPreviousOwner,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        owner = DeviceTypeTransferOwner.from_dict(d.pop("owner"))

        previous_owner = DeviceTypeTransferPreviousOwner.from_dict(
            d.pop("previousOwner")
        )

        def _parse_github(data: object) -> DeviceTypeTransferGithubType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                github_type_0 = check_device_type_transfer_github_type_0(data)

                return github_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceTypeTransferGithubType0 | None, data)

        github = _parse_github(d.pop("github"))

        grants = []
        _grants = d.pop("grants")
        for grants_item_data in _grants:
            grants_item = DeviceTypeTransferGrantsItem.from_dict(grants_item_data)

            grants.append(grants_item)

        device_type_transfer = cls(
            id=id,
            name=name,
            owner=owner,
            previous_owner=previous_owner,
            github=github,
            grants=grants,
        )

        device_type_transfer.additional_properties = d
        return device_type_transfer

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

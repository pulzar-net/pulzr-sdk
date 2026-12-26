from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.change_gateway_settings_request_wait_for import (
    ChangeGatewaySettingsRequestWaitFor,
    check_change_gateway_settings_request_wait_for,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.change_gateway_settings_request_change import (
        ChangeGatewaySettingsRequestChange,
    )


T = TypeVar("T", bound="ChangeGatewaySettingsRequest")


@_attrs_define
class ChangeGatewaySettingsRequest:
    """
    Attributes:
        changes (list[ChangeGatewaySettingsRequestChange]):
        wait_for (ChangeGatewaySettingsRequestWaitFor | Unset):
        over_cellular (bool | Unset):
    """

    changes: list[ChangeGatewaySettingsRequestChange]
    wait_for: ChangeGatewaySettingsRequestWaitFor | Unset = UNSET
    over_cellular: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changes = []
        for changes_item_data in self.changes:
            changes_item = changes_item_data.to_dict()
            changes.append(changes_item)

        wait_for: str | Unset = UNSET
        if not isinstance(self.wait_for, Unset):
            wait_for = self.wait_for

        over_cellular = self.over_cellular

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "changes": changes,
            }
        )
        if wait_for is not UNSET:
            field_dict["waitFor"] = wait_for
        if over_cellular is not UNSET:
            field_dict["overCellular"] = over_cellular

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.change_gateway_settings_request_change import (
            ChangeGatewaySettingsRequestChange,  # noqa: PLC0415
        )

        d = dict(src_dict)
        changes = []
        _changes = d.pop("changes")
        for changes_item_data in _changes:
            changes_item = ChangeGatewaySettingsRequestChange.from_dict(
                changes_item_data
            )

            changes.append(changes_item)

        _wait_for = d.pop("waitFor", UNSET)
        wait_for: ChangeGatewaySettingsRequestWaitFor | Unset
        if isinstance(_wait_for, Unset):
            wait_for = UNSET
        else:
            wait_for = check_change_gateway_settings_request_wait_for(_wait_for)

        over_cellular = d.pop("overCellular", UNSET)

        change_gateway_settings_request = cls(
            changes=changes,
            wait_for=wait_for,
            over_cellular=over_cellular,
        )

        change_gateway_settings_request.additional_properties = d
        return change_gateway_settings_request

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

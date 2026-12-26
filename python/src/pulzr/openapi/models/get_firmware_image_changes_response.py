from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_firmware_image_changes_response_status_type_0 import (
    GetFirmwareImageChangesResponseStatusType0,
    check_get_firmware_image_changes_response_status_type_0,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_firmware_image_changes_response_commit import (
        GetFirmwareImageChangesResponseCommit,
    )


T = TypeVar("T", bound="GetFirmwareImageChangesResponse")


@_attrs_define
class GetFirmwareImageChangesResponse:
    """
    Attributes:
        status (GetFirmwareImageChangesResponseStatusType0 | None | Unset):
        commits (list[GetFirmwareImageChangesResponseCommit] | None | Unset):
    """

    status: GetFirmwareImageChangesResponseStatusType0 | None | Unset = UNSET
    commits: list[GetFirmwareImageChangesResponseCommit] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, str):
            status = self.status
        else:
            status = self.status

        commits: list[dict[str, Any]] | None | Unset
        if isinstance(self.commits, Unset):
            commits = UNSET
        elif isinstance(self.commits, list):
            commits = []
            for commits_type_0_item_data in self.commits:
                commits_type_0_item = commits_type_0_item_data.to_dict()
                commits.append(commits_type_0_item)

        else:
            commits = self.commits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if commits is not UNSET:
            field_dict["commits"] = commits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_firmware_image_changes_response_commit import (
            GetFirmwareImageChangesResponseCommit,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_status(
            data: object,
        ) -> GetFirmwareImageChangesResponseStatusType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_0 = check_get_firmware_image_changes_response_status_type_0(
                    data
                )

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetFirmwareImageChangesResponseStatusType0 | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_commits(
            data: object,
        ) -> list[GetFirmwareImageChangesResponseCommit] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                commits_type_0 = []
                _commits_type_0 = data
                for commits_type_0_item_data in _commits_type_0:
                    commits_type_0_item = (
                        GetFirmwareImageChangesResponseCommit.from_dict(
                            commits_type_0_item_data
                        )
                    )

                    commits_type_0.append(commits_type_0_item)

                return commits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetFirmwareImageChangesResponseCommit] | None | Unset, data
            )

        commits = _parse_commits(d.pop("commits", UNSET))

        get_firmware_image_changes_response = cls(
            status=status,
            commits=commits,
        )

        get_firmware_image_changes_response.additional_properties = d
        return get_firmware_image_changes_response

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

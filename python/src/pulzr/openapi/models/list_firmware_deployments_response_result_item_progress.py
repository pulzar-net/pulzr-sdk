from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListFirmwareDeploymentsResponseResultItemProgress")


@_attrs_define
class ListFirmwareDeploymentsResponseResultItemProgress:
    """
    Attributes:
        total (int | Unset):
        pending (int | Unset):
        multicast_setup (int | Unset):
        fragmentation_setup (int | Unset):
        session (int | Unset):
        status_check (int | Unset):
        completed (int | Unset):
        failed (int | Unset):
    """

    total: int | Unset = UNSET
    pending: int | Unset = UNSET
    multicast_setup: int | Unset = UNSET
    fragmentation_setup: int | Unset = UNSET
    session: int | Unset = UNSET
    status_check: int | Unset = UNSET
    completed: int | Unset = UNSET
    failed: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total = self.total

        pending = self.pending

        multicast_setup = self.multicast_setup

        fragmentation_setup = self.fragmentation_setup

        session = self.session

        status_check = self.status_check

        completed = self.completed

        failed = self.failed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total is not UNSET:
            field_dict["total"] = total
        if pending is not UNSET:
            field_dict["pending"] = pending
        if multicast_setup is not UNSET:
            field_dict["multicast_setup"] = multicast_setup
        if fragmentation_setup is not UNSET:
            field_dict["fragmentation_setup"] = fragmentation_setup
        if session is not UNSET:
            field_dict["session"] = session
        if status_check is not UNSET:
            field_dict["status_check"] = status_check
        if completed is not UNSET:
            field_dict["completed"] = completed
        if failed is not UNSET:
            field_dict["failed"] = failed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        pending = d.pop("pending", UNSET)

        multicast_setup = d.pop("multicast_setup", UNSET)

        fragmentation_setup = d.pop("fragmentation_setup", UNSET)

        session = d.pop("session", UNSET)

        status_check = d.pop("status_check", UNSET)

        completed = d.pop("completed", UNSET)

        failed = d.pop("failed", UNSET)

        list_firmware_deployments_response_result_item_progress = cls(
            total=total,
            pending=pending,
            multicast_setup=multicast_setup,
            fragmentation_setup=fragmentation_setup,
            session=session,
            status_check=status_check,
            completed=completed,
            failed=failed,
        )

        list_firmware_deployments_response_result_item_progress.additional_properties = d
        return list_firmware_deployments_response_result_item_progress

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

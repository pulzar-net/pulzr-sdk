from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_firmware_deployments_response_result_item_device_stage import (
    ListFirmwareDeploymentsResponseResultItemDeviceStage,
    check_list_firmware_deployments_response_result_item_device_stage,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListFirmwareDeploymentsResponseResultItemDevice")


@_attrs_define
class ListFirmwareDeploymentsResponseResultItemDevice:
    """
    Attributes:
        dev_eui (str | Unset):
        stage (ListFirmwareDeploymentsResponseResultItemDeviceStage | Unset):
        error (None | str | Unset):
        multicast_setup_at (None | str | Unset):
        fragmentation_setup_at (None | str | Unset):
        session_at (None | str | Unset):
        status_check_at (None | str | Unset):
        completed_at (None | str | Unset):
    """

    dev_eui: str | Unset = UNSET
    stage: ListFirmwareDeploymentsResponseResultItemDeviceStage | Unset = UNSET
    error: None | str | Unset = UNSET
    multicast_setup_at: None | str | Unset = UNSET
    fragmentation_setup_at: None | str | Unset = UNSET
    session_at: None | str | Unset = UNSET
    status_check_at: None | str | Unset = UNSET
    completed_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        stage: str | Unset = UNSET
        if not isinstance(self.stage, Unset):
            stage = self.stage

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        multicast_setup_at: None | str | Unset
        if isinstance(self.multicast_setup_at, Unset):
            multicast_setup_at = UNSET
        else:
            multicast_setup_at = self.multicast_setup_at

        fragmentation_setup_at: None | str | Unset
        if isinstance(self.fragmentation_setup_at, Unset):
            fragmentation_setup_at = UNSET
        else:
            fragmentation_setup_at = self.fragmentation_setup_at

        session_at: None | str | Unset
        if isinstance(self.session_at, Unset):
            session_at = UNSET
        else:
            session_at = self.session_at

        status_check_at: None | str | Unset
        if isinstance(self.status_check_at, Unset):
            status_check_at = UNSET
        else:
            status_check_at = self.status_check_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = self.completed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if stage is not UNSET:
            field_dict["stage"] = stage
        if error is not UNSET:
            field_dict["error"] = error
        if multicast_setup_at is not UNSET:
            field_dict["multicastSetupAt"] = multicast_setup_at
        if fragmentation_setup_at is not UNSET:
            field_dict["fragmentationSetupAt"] = fragmentation_setup_at
        if session_at is not UNSET:
            field_dict["sessionAt"] = session_at
        if status_check_at is not UNSET:
            field_dict["statusCheckAt"] = status_check_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        _stage = d.pop("stage", UNSET)
        stage: ListFirmwareDeploymentsResponseResultItemDeviceStage | Unset
        if isinstance(_stage, Unset):
            stage = UNSET
        else:
            stage = check_list_firmware_deployments_response_result_item_device_stage(
                _stage
            )

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_multicast_setup_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        multicast_setup_at = _parse_multicast_setup_at(d.pop("multicastSetupAt", UNSET))

        def _parse_fragmentation_setup_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fragmentation_setup_at = _parse_fragmentation_setup_at(
            d.pop("fragmentationSetupAt", UNSET)
        )

        def _parse_session_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        session_at = _parse_session_at(d.pop("sessionAt", UNSET))

        def _parse_status_check_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_check_at = _parse_status_check_at(d.pop("statusCheckAt", UNSET))

        def _parse_completed_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))

        list_firmware_deployments_response_result_item_device = cls(
            dev_eui=dev_eui,
            stage=stage,
            error=error,
            multicast_setup_at=multicast_setup_at,
            fragmentation_setup_at=fragmentation_setup_at,
            session_at=session_at,
            status_check_at=status_check_at,
            completed_at=completed_at,
        )

        list_firmware_deployments_response_result_item_device.additional_properties = d
        return list_firmware_deployments_response_result_item_device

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

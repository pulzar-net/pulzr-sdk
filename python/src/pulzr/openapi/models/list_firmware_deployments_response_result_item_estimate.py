from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_firmware_deployments_response_result_item_estimate_setup_seconds import (
        ListFirmwareDeploymentsResponseResultItemEstimateSetupSeconds,
    )
    from ..models.list_firmware_deployments_response_result_item_estimate_total_seconds import (
        ListFirmwareDeploymentsResponseResultItemEstimateTotalSeconds,
    )


T = TypeVar("T", bound="ListFirmwareDeploymentsResponseResultItemEstimate")


@_attrs_define
class ListFirmwareDeploymentsResponseResultItemEstimate:
    """Null for a region without a payload table here (AS923, AU915).

    Attributes:
        fragment_size (int | Unset):
        fragments (int | Unset):
        redundant_fragments (int | Unset):
        frames (int | Unset):
        airtime_per_frame_ms (float | Unset):
        airtime_seconds (int | Unset):
        spacing_seconds (float | Unset):
        duty_cycle (float | None | Unset):
        session_seconds (int | Unset):
        setup_seconds (ListFirmwareDeploymentsResponseResultItemEstimateSetupSeconds | Unset):
        total_seconds (ListFirmwareDeploymentsResponseResultItemEstimateTotalSeconds | Unset):
    """

    fragment_size: int | Unset = UNSET
    fragments: int | Unset = UNSET
    redundant_fragments: int | Unset = UNSET
    frames: int | Unset = UNSET
    airtime_per_frame_ms: float | Unset = UNSET
    airtime_seconds: int | Unset = UNSET
    spacing_seconds: float | Unset = UNSET
    duty_cycle: float | None | Unset = UNSET
    session_seconds: int | Unset = UNSET
    setup_seconds: (
        ListFirmwareDeploymentsResponseResultItemEstimateSetupSeconds | Unset
    ) = UNSET
    total_seconds: (
        ListFirmwareDeploymentsResponseResultItemEstimateTotalSeconds | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fragment_size = self.fragment_size

        fragments = self.fragments

        redundant_fragments = self.redundant_fragments

        frames = self.frames

        airtime_per_frame_ms = self.airtime_per_frame_ms

        airtime_seconds = self.airtime_seconds

        spacing_seconds = self.spacing_seconds

        duty_cycle: float | None | Unset
        if isinstance(self.duty_cycle, Unset):
            duty_cycle = UNSET
        else:
            duty_cycle = self.duty_cycle

        session_seconds = self.session_seconds

        setup_seconds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.setup_seconds, Unset):
            setup_seconds = self.setup_seconds.to_dict()

        total_seconds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_seconds, Unset):
            total_seconds = self.total_seconds.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fragment_size is not UNSET:
            field_dict["fragmentSize"] = fragment_size
        if fragments is not UNSET:
            field_dict["fragments"] = fragments
        if redundant_fragments is not UNSET:
            field_dict["redundantFragments"] = redundant_fragments
        if frames is not UNSET:
            field_dict["frames"] = frames
        if airtime_per_frame_ms is not UNSET:
            field_dict["airtimePerFrameMs"] = airtime_per_frame_ms
        if airtime_seconds is not UNSET:
            field_dict["airtimeSeconds"] = airtime_seconds
        if spacing_seconds is not UNSET:
            field_dict["spacingSeconds"] = spacing_seconds
        if duty_cycle is not UNSET:
            field_dict["dutyCycle"] = duty_cycle
        if session_seconds is not UNSET:
            field_dict["sessionSeconds"] = session_seconds
        if setup_seconds is not UNSET:
            field_dict["setupSeconds"] = setup_seconds
        if total_seconds is not UNSET:
            field_dict["totalSeconds"] = total_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_firmware_deployments_response_result_item_estimate_setup_seconds import (
            ListFirmwareDeploymentsResponseResultItemEstimateSetupSeconds,  # noqa: PLC0415
        )
        from ..models.list_firmware_deployments_response_result_item_estimate_total_seconds import (
            ListFirmwareDeploymentsResponseResultItemEstimateTotalSeconds,  # noqa: PLC0415
        )

        d = dict(src_dict)
        fragment_size = d.pop("fragmentSize", UNSET)

        fragments = d.pop("fragments", UNSET)

        redundant_fragments = d.pop("redundantFragments", UNSET)

        frames = d.pop("frames", UNSET)

        airtime_per_frame_ms = d.pop("airtimePerFrameMs", UNSET)

        airtime_seconds = d.pop("airtimeSeconds", UNSET)

        spacing_seconds = d.pop("spacingSeconds", UNSET)

        def _parse_duty_cycle(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        duty_cycle = _parse_duty_cycle(d.pop("dutyCycle", UNSET))

        session_seconds = d.pop("sessionSeconds", UNSET)

        _setup_seconds = d.pop("setupSeconds", UNSET)
        setup_seconds: (
            ListFirmwareDeploymentsResponseResultItemEstimateSetupSeconds | Unset
        )
        if isinstance(_setup_seconds, Unset):
            setup_seconds = UNSET
        else:
            setup_seconds = (
                ListFirmwareDeploymentsResponseResultItemEstimateSetupSeconds.from_dict(
                    _setup_seconds
                )
            )

        _total_seconds = d.pop("totalSeconds", UNSET)
        total_seconds: (
            ListFirmwareDeploymentsResponseResultItemEstimateTotalSeconds | Unset
        )
        if isinstance(_total_seconds, Unset):
            total_seconds = UNSET
        else:
            total_seconds = (
                ListFirmwareDeploymentsResponseResultItemEstimateTotalSeconds.from_dict(
                    _total_seconds
                )
            )

        list_firmware_deployments_response_result_item_estimate = cls(
            fragment_size=fragment_size,
            fragments=fragments,
            redundant_fragments=redundant_fragments,
            frames=frames,
            airtime_per_frame_ms=airtime_per_frame_ms,
            airtime_seconds=airtime_seconds,
            spacing_seconds=spacing_seconds,
            duty_cycle=duty_cycle,
            session_seconds=session_seconds,
            setup_seconds=setup_seconds,
            total_seconds=total_seconds,
        )

        list_firmware_deployments_response_result_item_estimate.additional_properties = d
        return list_firmware_deployments_response_result_item_estimate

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

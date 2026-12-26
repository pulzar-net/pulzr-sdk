from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_diagnosis import DeviceDiagnosis


T = TypeVar("T", bound="DeviceDiagnoses")


@_attrs_define
class DeviceDiagnoses:
    """
    Attributes:
        dev_eui (str | Unset):
        current (DeviceDiagnosis | None | Unset):
        history (list[DeviceDiagnosis] | Unset):
    """

    dev_eui: str | Unset = UNSET
    current: DeviceDiagnosis | None | Unset = UNSET
    history: list[DeviceDiagnosis] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_diagnosis import DeviceDiagnosis  # noqa: PLC0415

        dev_eui = self.dev_eui

        current: dict[str, Any] | None | Unset
        if isinstance(self.current, Unset):
            current = UNSET
        elif isinstance(self.current, DeviceDiagnosis):
            current = self.current.to_dict()
        else:
            current = self.current

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if current is not UNSET:
            field_dict["current"] = current
        if history is not UNSET:
            field_dict["history"] = history

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_diagnosis import DeviceDiagnosis  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        def _parse_current(data: object) -> DeviceDiagnosis | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_type_0 = DeviceDiagnosis.from_dict(data)

                return current_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceDiagnosis | None | Unset, data)

        current = _parse_current(d.pop("current", UNSET))

        _history = d.pop("history", UNSET)
        history: list[DeviceDiagnosis] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = DeviceDiagnosis.from_dict(history_item_data)

                history.append(history_item)

        device_diagnoses = cls(
            dev_eui=dev_eui,
            current=current,
            history=history,
        )

        device_diagnoses.additional_properties = d
        return device_diagnoses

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

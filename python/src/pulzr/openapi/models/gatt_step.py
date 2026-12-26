from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gatt_step_result import GattStepResult, check_gatt_step_result
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gatt_step_data import GattStepData


T = TypeVar("T", bound="GattStep")


@_attrs_define
class GattStep:
    """
    Attributes:
        step (int | Unset):
        op (str | Unset): The gateway intent: ble.read, ble.write, ble.notify, ble.close, gatt.discover, ble.smp.upload,
            ble.smp.images.
        result (GattStepResult | Unset):
        reason (str | Unset): invalid, busy, error, undeliverable or expired.
        detail (str | Unset):
        session (str | Unset): <gateway>/<MAC>.
        data (GattStepData | Unset): A read: {hex, base64, text?}; subscribe: {frames}; connect: services; SMP: what the
            gateway answers.
    """

    step: int | Unset = UNSET
    op: str | Unset = UNSET
    result: GattStepResult | Unset = UNSET
    reason: str | Unset = UNSET
    detail: str | Unset = UNSET
    session: str | Unset = UNSET
    data: GattStepData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step = self.step

        op = self.op

        result: str | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result

        reason = self.reason

        detail = self.detail

        session = self.session

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if step is not UNSET:
            field_dict["step"] = step
        if op is not UNSET:
            field_dict["op"] = op
        if result is not UNSET:
            field_dict["result"] = result
        if reason is not UNSET:
            field_dict["reason"] = reason
        if detail is not UNSET:
            field_dict["detail"] = detail
        if session is not UNSET:
            field_dict["session"] = session
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gatt_step_data import GattStepData  # noqa: PLC0415

        d = dict(src_dict)
        step = d.pop("step", UNSET)

        op = d.pop("op", UNSET)

        _result = d.pop("result", UNSET)
        result: GattStepResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = check_gatt_step_result(_result)

        reason = d.pop("reason", UNSET)

        detail = d.pop("detail", UNSET)

        session = d.pop("session", UNSET)

        _data = d.pop("data", UNSET)
        data: GattStepData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = GattStepData.from_dict(_data)

        gatt_step = cls(
            step=step,
            op=op,
            result=result,
            reason=reason,
            detail=detail,
            session=session,
            data=data,
        )

        gatt_step.additional_properties = d
        return gatt_step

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

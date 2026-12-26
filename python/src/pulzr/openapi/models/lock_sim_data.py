from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.lock_sim_data_state import LockSimDataState, check_lock_sim_data_state
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_gateway import EventGateway


T = TypeVar("T", bound="LockSimData")


@_attrs_define
class LockSimData:
    """`lock.sim_mismatch` and `lock.sim_accepted`.

    Attributes:
        gateway (EventGateway):
        state (LockSimDataState):
        summary (str):
        at (datetime.datetime):
        iccid (None | str | Unset): The SIM in the modem, on a mismatch.
    """

    gateway: EventGateway
    state: LockSimDataState
    summary: str
    at: datetime.datetime
    iccid: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway.to_dict()

        state: str = self.state

        summary = self.summary

        at = self.at.isoformat()

        iccid: None | str | Unset
        if isinstance(self.iccid, Unset):
            iccid = UNSET
        else:
            iccid = self.iccid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gateway": gateway,
                "state": state,
                "summary": summary,
                "at": at,
            }
        )
        if iccid is not UNSET:
            field_dict["iccid"] = iccid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_gateway import EventGateway  # noqa: PLC0415

        d = dict(src_dict)
        gateway = EventGateway.from_dict(d.pop("gateway"))

        state = check_lock_sim_data_state(d.pop("state"))

        summary = d.pop("summary")

        at = datetime.datetime.fromisoformat(d.pop("at"))

        def _parse_iccid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        iccid = _parse_iccid(d.pop("iccid", UNSET))

        lock_sim_data = cls(
            gateway=gateway,
            state=state,
            summary=summary,
            at=at,
            iccid=iccid,
        )

        lock_sim_data.additional_properties = d
        return lock_sim_data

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

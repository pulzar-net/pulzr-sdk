from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gateway_backhaul_declared_type_0 import (
    GatewayBackhaulDeclaredType0,
    check_gateway_backhaul_declared_type_0,
)
from ..models.gateway_backhaul_type_0 import (
    GatewayBackhaulType0,
    check_gateway_backhaul_type_0,
)
from ..models.gateway_bluetooth_type_0 import (
    GatewayBluetoothType0,
    check_gateway_bluetooth_type_0,
)
from ..models.gateway_can_item import GatewayCanItem, check_gateway_can_item
from ..models.gateway_management_type_0 import (
    GatewayManagementType0,
    check_gateway_management_type_0,
)
from ..models.gateway_modem_kind_type_0 import (
    GatewayModemKindType0,
    check_gateway_modem_kind_type_0,
)
from ..models.gateway_radios_item import GatewayRadiosItem, check_gateway_radios_item
from ..models.gateway_state_type_0 import GatewayStateType0, check_gateway_state_type_0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_sim_slot import GatewaySimSlot


T = TypeVar("T", bound="Gateway")


@_attrs_define
class Gateway:
    """
    Attributes:
        gateway_id (str): EUI-64.
        name (None | str):
        radios (list[GatewayRadiosItem]):
        last_seen_at (datetime.datetime | None):
        state (GatewayStateType0 | None):
        uuid (None | str | Unset): The gateway's identity on the network and the broker.
        model (None | str | Unset): A key from /api/v1/gateways/models, or a Bluetooth gateway model.
        management (GatewayManagementType0 | None | Unset): What runs it, PulzrOS or a gateway support package; null for
            third-party firmware.
        bluetooth (GatewayBluetoothType0 | None | Unset): Whether it is scanning; null without a Bluetooth radio.
        firmware (None | str | Unset):
        cs_tenant_id (None | str | Unset): The LNS tenant holding it.
        org_alias (None | str | Unset):
        org_name (None | str | Unset):
        latitude (float | None | Unset):
        longitude (float | None | Unset):
        altitude_m (float | None | Unset):
        orphaned (bool | Unset):
        backhaul (GatewayBackhaulType0 | None | Unset): Stated, or `cellular` inferred from a bound SIM.
        backhaul_declared (GatewayBackhaulDeclaredType0 | None | Unset):
        sim_iccid (None | str | Unset): Shown to the owning org and staff.
        modem_present (bool | None | Unset): Whether it reported a modem. False is a gateway that has none, where no SIM
            is offered; null is one that never says.
        modem_kind (GatewayModemKindType0 | None | Unset): How its cellular uplink is driven, as it reported.
        sim_slots (list[GatewaySimSlot] | None | Unset): Each SIM holder, from a modem with more than one; null
            otherwise.
        reachable (bool | Unset): Whether a management path exists (address, SIM or tunnel). Owning org and staff.
        notes (None | str | Unset):
        can (list[GatewayCanItem] | Unset): What the caller may do to this gateway: `read`, `manage`,
            `console`, `shell`, `transfer`, `release`. Org admins of the
            owner get all of them (`console` and `shell` for a person only,
            and not through another org's network); members `read`;
            network staff all of them on every gateway, owned or not.
            `addons` (install or remove an add-on) is for a person only;
            `lock` (which add-on capabilities a gateway may never get) is
            staff's alone.
            Empty for an org on a gateway no org owns, which it sees on the
            map only.
    """

    gateway_id: str
    name: None | str
    radios: list[GatewayRadiosItem]
    last_seen_at: datetime.datetime | None
    state: GatewayStateType0 | None
    uuid: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    management: GatewayManagementType0 | None | Unset = UNSET
    bluetooth: GatewayBluetoothType0 | None | Unset = UNSET
    firmware: None | str | Unset = UNSET
    cs_tenant_id: None | str | Unset = UNSET
    org_alias: None | str | Unset = UNSET
    org_name: None | str | Unset = UNSET
    latitude: float | None | Unset = UNSET
    longitude: float | None | Unset = UNSET
    altitude_m: float | None | Unset = UNSET
    orphaned: bool | Unset = UNSET
    backhaul: GatewayBackhaulType0 | None | Unset = UNSET
    backhaul_declared: GatewayBackhaulDeclaredType0 | None | Unset = UNSET
    sim_iccid: None | str | Unset = UNSET
    modem_present: bool | None | Unset = UNSET
    modem_kind: GatewayModemKindType0 | None | Unset = UNSET
    sim_slots: list[GatewaySimSlot] | None | Unset = UNSET
    reachable: bool | Unset = UNSET
    notes: None | str | Unset = UNSET
    can: list[GatewayCanItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        name: None | str
        name = self.name

        radios = []
        for radios_item_data in self.radios:
            radios_item: str = radios_item_data
            radios.append(radios_item)

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at

        state: None | str
        if isinstance(self.state, str):
            state = self.state
        else:
            state = self.state

        uuid: None | str | Unset
        if isinstance(self.uuid, Unset):
            uuid = UNSET
        else:
            uuid = self.uuid

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        management: None | str | Unset
        if isinstance(self.management, Unset):
            management = UNSET
        elif isinstance(self.management, str):
            management = self.management
        else:
            management = self.management

        bluetooth: None | str | Unset
        if isinstance(self.bluetooth, Unset):
            bluetooth = UNSET
        elif isinstance(self.bluetooth, str):
            bluetooth = self.bluetooth
        else:
            bluetooth = self.bluetooth

        firmware: None | str | Unset
        if isinstance(self.firmware, Unset):
            firmware = UNSET
        else:
            firmware = self.firmware

        cs_tenant_id: None | str | Unset
        if isinstance(self.cs_tenant_id, Unset):
            cs_tenant_id = UNSET
        else:
            cs_tenant_id = self.cs_tenant_id

        org_alias: None | str | Unset
        if isinstance(self.org_alias, Unset):
            org_alias = UNSET
        else:
            org_alias = self.org_alias

        org_name: None | str | Unset
        if isinstance(self.org_name, Unset):
            org_name = UNSET
        else:
            org_name = self.org_name

        latitude: float | None | Unset
        if isinstance(self.latitude, Unset):
            latitude = UNSET
        else:
            latitude = self.latitude

        longitude: float | None | Unset
        if isinstance(self.longitude, Unset):
            longitude = UNSET
        else:
            longitude = self.longitude

        altitude_m: float | None | Unset
        if isinstance(self.altitude_m, Unset):
            altitude_m = UNSET
        else:
            altitude_m = self.altitude_m

        orphaned = self.orphaned

        backhaul: None | str | Unset
        if isinstance(self.backhaul, Unset):
            backhaul = UNSET
        elif isinstance(self.backhaul, str):
            backhaul = self.backhaul
        else:
            backhaul = self.backhaul

        backhaul_declared: None | str | Unset
        if isinstance(self.backhaul_declared, Unset):
            backhaul_declared = UNSET
        elif isinstance(self.backhaul_declared, str):
            backhaul_declared = self.backhaul_declared
        else:
            backhaul_declared = self.backhaul_declared

        sim_iccid: None | str | Unset
        if isinstance(self.sim_iccid, Unset):
            sim_iccid = UNSET
        else:
            sim_iccid = self.sim_iccid

        modem_present: bool | None | Unset
        if isinstance(self.modem_present, Unset):
            modem_present = UNSET
        else:
            modem_present = self.modem_present

        modem_kind: None | str | Unset
        if isinstance(self.modem_kind, Unset):
            modem_kind = UNSET
        elif isinstance(self.modem_kind, str):
            modem_kind = self.modem_kind
        else:
            modem_kind = self.modem_kind

        sim_slots: list[dict[str, Any]] | None | Unset
        if isinstance(self.sim_slots, Unset):
            sim_slots = UNSET
        elif isinstance(self.sim_slots, list):
            sim_slots = []
            for sim_slots_type_0_item_data in self.sim_slots:
                sim_slots_type_0_item = sim_slots_type_0_item_data.to_dict()
                sim_slots.append(sim_slots_type_0_item)

        else:
            sim_slots = self.sim_slots

        reachable = self.reachable

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        can: list[str] | Unset = UNSET
        if not isinstance(self.can, Unset):
            can = []
            for can_item_data in self.can:
                can_item: str = can_item_data
                can.append(can_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gatewayId": gateway_id,
                "name": name,
                "radios": radios,
                "lastSeenAt": last_seen_at,
                "state": state,
            }
        )
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if model is not UNSET:
            field_dict["model"] = model
        if management is not UNSET:
            field_dict["management"] = management
        if bluetooth is not UNSET:
            field_dict["bluetooth"] = bluetooth
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if cs_tenant_id is not UNSET:
            field_dict["csTenantId"] = cs_tenant_id
        if org_alias is not UNSET:
            field_dict["orgAlias"] = org_alias
        if org_name is not UNSET:
            field_dict["orgName"] = org_name
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if altitude_m is not UNSET:
            field_dict["altitudeM"] = altitude_m
        if orphaned is not UNSET:
            field_dict["orphaned"] = orphaned
        if backhaul is not UNSET:
            field_dict["backhaul"] = backhaul
        if backhaul_declared is not UNSET:
            field_dict["backhaulDeclared"] = backhaul_declared
        if sim_iccid is not UNSET:
            field_dict["simIccid"] = sim_iccid
        if modem_present is not UNSET:
            field_dict["modemPresent"] = modem_present
        if modem_kind is not UNSET:
            field_dict["modemKind"] = modem_kind
        if sim_slots is not UNSET:
            field_dict["simSlots"] = sim_slots
        if reachable is not UNSET:
            field_dict["reachable"] = reachable
        if notes is not UNSET:
            field_dict["notes"] = notes
        if can is not UNSET:
            field_dict["can"] = can

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_sim_slot import GatewaySimSlot  # noqa: PLC0415

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        radios = []
        _radios = d.pop("radios")
        for radios_item_data in _radios:
            radios_item = check_gateway_radios_item(radios_item_data)

            radios.append(radios_item)

        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("lastSeenAt"))

        def _parse_state(data: object) -> GatewayStateType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_0 = check_gateway_state_type_0(data)

                return state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayStateType0 | None, data)

        state = _parse_state(d.pop("state"))

        def _parse_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uuid = _parse_uuid(d.pop("uuid", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_management(data: object) -> GatewayManagementType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                management_type_0 = check_gateway_management_type_0(data)

                return management_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayManagementType0 | None | Unset, data)

        management = _parse_management(d.pop("management", UNSET))

        def _parse_bluetooth(data: object) -> GatewayBluetoothType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bluetooth_type_0 = check_gateway_bluetooth_type_0(data)

                return bluetooth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayBluetoothType0 | None | Unset, data)

        bluetooth = _parse_bluetooth(d.pop("bluetooth", UNSET))

        def _parse_firmware(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        firmware = _parse_firmware(d.pop("firmware", UNSET))

        def _parse_cs_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cs_tenant_id = _parse_cs_tenant_id(d.pop("csTenantId", UNSET))

        def _parse_org_alias(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        org_alias = _parse_org_alias(d.pop("orgAlias", UNSET))

        def _parse_org_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        org_name = _parse_org_name(d.pop("orgName", UNSET))

        def _parse_latitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        latitude = _parse_latitude(d.pop("latitude", UNSET))

        def _parse_longitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        longitude = _parse_longitude(d.pop("longitude", UNSET))

        def _parse_altitude_m(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        altitude_m = _parse_altitude_m(d.pop("altitudeM", UNSET))

        orphaned = d.pop("orphaned", UNSET)

        def _parse_backhaul(data: object) -> GatewayBackhaulType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                backhaul_type_0 = check_gateway_backhaul_type_0(data)

                return backhaul_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayBackhaulType0 | None | Unset, data)

        backhaul = _parse_backhaul(d.pop("backhaul", UNSET))

        def _parse_backhaul_declared(
            data: object,
        ) -> GatewayBackhaulDeclaredType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                backhaul_declared_type_0 = check_gateway_backhaul_declared_type_0(data)

                return backhaul_declared_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayBackhaulDeclaredType0 | None | Unset, data)

        backhaul_declared = _parse_backhaul_declared(d.pop("backhaulDeclared", UNSET))

        def _parse_sim_iccid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sim_iccid = _parse_sim_iccid(d.pop("simIccid", UNSET))

        def _parse_modem_present(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        modem_present = _parse_modem_present(d.pop("modemPresent", UNSET))

        def _parse_modem_kind(data: object) -> GatewayModemKindType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modem_kind_type_0 = check_gateway_modem_kind_type_0(data)

                return modem_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayModemKindType0 | None | Unset, data)

        modem_kind = _parse_modem_kind(d.pop("modemKind", UNSET))

        def _parse_sim_slots(data: object) -> list[GatewaySimSlot] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sim_slots_type_0 = []
                _sim_slots_type_0 = data
                for sim_slots_type_0_item_data in _sim_slots_type_0:
                    sim_slots_type_0_item = GatewaySimSlot.from_dict(
                        sim_slots_type_0_item_data
                    )

                    sim_slots_type_0.append(sim_slots_type_0_item)

                return sim_slots_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GatewaySimSlot] | None | Unset, data)

        sim_slots = _parse_sim_slots(d.pop("simSlots", UNSET))

        reachable = d.pop("reachable", UNSET)

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        _can = d.pop("can", UNSET)
        can: list[GatewayCanItem] | Unset = UNSET
        if _can is not UNSET:
            can = []
            for can_item_data in _can:
                can_item = check_gateway_can_item(can_item_data)

                can.append(can_item)

        gateway = cls(
            gateway_id=gateway_id,
            name=name,
            radios=radios,
            last_seen_at=last_seen_at,
            state=state,
            uuid=uuid,
            model=model,
            management=management,
            bluetooth=bluetooth,
            firmware=firmware,
            cs_tenant_id=cs_tenant_id,
            org_alias=org_alias,
            org_name=org_name,
            latitude=latitude,
            longitude=longitude,
            altitude_m=altitude_m,
            orphaned=orphaned,
            backhaul=backhaul,
            backhaul_declared=backhaul_declared,
            sim_iccid=sim_iccid,
            modem_present=modem_present,
            modem_kind=modem_kind,
            sim_slots=sim_slots,
            reachable=reachable,
            notes=notes,
            can=can,
        )

        gateway.additional_properties = d
        return gateway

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

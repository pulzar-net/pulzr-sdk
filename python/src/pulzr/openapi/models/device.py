from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_transport import DeviceTransport, check_device_transport
from ..models.device_transports_item import (
    DeviceTransportsItem,
    check_device_transports_item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_adapter_type_0 import DeviceAdapterType0
    from ..models.device_children_item import DeviceChildrenItem
    from ..models.device_device_type import DeviceDeviceType
    from ..models.device_field import DeviceField
    from ..models.device_ip_type_0 import DeviceIpType0
    from ..models.device_isolated_type_0 import DeviceIsolatedType0
    from ..models.device_latest import DeviceLatest
    from ..models.device_parent import DeviceParent
    from ..models.device_reporting import DeviceReporting
    from ..models.device_retention_type_0 import DeviceRetentionType0
    from ..models.device_totals import DeviceTotals


T = TypeVar("T", bound="Device")


@_attrs_define
class Device:
    """
    Attributes:
        dev_eui (str):
        transport (DeviceTransport): How it is registered; which sections its page has follows from this and
            `transports`.
        transports (list[DeviceTransportsItem]): Every radio it can be reached by: both, for an LNS device with a MAC.
        min_rssi (int | None): Bluetooth only: the weakest signal it is heard at.
        isolated (DeviceIsolatedType0 | None): Cut off with an unplugged radio: `gatewayId`, `radio` and `since`; null
            when not.
        ip (DeviceIpType0 | None): An IP device only: what it enrolled as, its last state, its package and how it is
            reached.
        adapter (DeviceAdapterType0 | None): A device behind a gateway only: what it sits behind, where, and whether its
            adapter hears it.
        retention (DeviceRetentionType0 | None): How long its stored data is kept, when set shorter than the org's.
        mac (None | str): Bluetooth only.
        name (None | str):
        application_id (None | str): From the latest uplink; null for a device never heard.
        device_profile_id (None | str):
        device_type (DeviceDeviceType | None):
        reporting (DeviceReporting):
        totals (DeviceTotals):
        latest (DeviceLatest | None):
        fields (list[DeviceField]):
        parent (DeviceParent | None | Unset): The LoRa device that relays this Bluetooth sensor, from its paired list.
        children (list[DeviceChildrenItem] | None | Unset): The Bluetooth sensors this device relays; null when its type
            does not relay.
    """

    dev_eui: str
    transport: DeviceTransport
    transports: list[DeviceTransportsItem]
    min_rssi: int | None
    isolated: DeviceIsolatedType0 | None
    ip: DeviceIpType0 | None
    adapter: DeviceAdapterType0 | None
    retention: DeviceRetentionType0 | None
    mac: None | str
    name: None | str
    application_id: None | str
    device_profile_id: None | str
    device_type: DeviceDeviceType | None
    reporting: DeviceReporting
    totals: DeviceTotals
    latest: DeviceLatest | None
    fields: list[DeviceField]
    parent: DeviceParent | None | Unset = UNSET
    children: list[DeviceChildrenItem] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_adapter_type_0 import DeviceAdapterType0  # noqa: PLC0415
        from ..models.device_device_type import DeviceDeviceType  # noqa: PLC0415
        from ..models.device_ip_type_0 import DeviceIpType0  # noqa: PLC0415
        from ..models.device_isolated_type_0 import DeviceIsolatedType0  # noqa: PLC0415
        from ..models.device_latest import DeviceLatest  # noqa: PLC0415
        from ..models.device_parent import DeviceParent  # noqa: PLC0415
        from ..models.device_retention_type_0 import DeviceRetentionType0  # noqa: PLC0415

        dev_eui = self.dev_eui

        transport: str = self.transport

        transports = []
        for transports_item_data in self.transports:
            transports_item: str = transports_item_data
            transports.append(transports_item)

        min_rssi: int | None
        min_rssi = self.min_rssi

        isolated: dict[str, Any] | None
        if isinstance(self.isolated, DeviceIsolatedType0):
            isolated = self.isolated.to_dict()
        else:
            isolated = self.isolated

        ip: dict[str, Any] | None
        if isinstance(self.ip, DeviceIpType0):
            ip = self.ip.to_dict()
        else:
            ip = self.ip

        adapter: dict[str, Any] | None
        if isinstance(self.adapter, DeviceAdapterType0):
            adapter = self.adapter.to_dict()
        else:
            adapter = self.adapter

        retention: dict[str, Any] | None
        if isinstance(self.retention, DeviceRetentionType0):
            retention = self.retention.to_dict()
        else:
            retention = self.retention

        mac: None | str
        mac = self.mac

        name: None | str
        name = self.name

        application_id: None | str
        application_id = self.application_id

        device_profile_id: None | str
        device_profile_id = self.device_profile_id

        device_type: dict[str, Any] | None
        if isinstance(self.device_type, DeviceDeviceType):
            device_type = self.device_type.to_dict()
        else:
            device_type = self.device_type

        reporting = self.reporting.to_dict()

        totals = self.totals.to_dict()

        latest: dict[str, Any] | None
        if isinstance(self.latest, DeviceLatest):
            latest = self.latest.to_dict()
        else:
            latest = self.latest

        fields = []
        for fields_item_data in self.fields:
            fields_item = fields_item_data.to_dict()
            fields.append(fields_item)

        parent: dict[str, Any] | None | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        elif isinstance(self.parent, DeviceParent):
            parent = self.parent.to_dict()
        else:
            parent = self.parent

        children: list[dict[str, Any]] | None | Unset
        if isinstance(self.children, Unset):
            children = UNSET
        elif isinstance(self.children, list):
            children = []
            for children_type_0_item_data in self.children:
                children_type_0_item = children_type_0_item_data.to_dict()
                children.append(children_type_0_item)

        else:
            children = self.children

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "transport": transport,
                "transports": transports,
                "minRssi": min_rssi,
                "isolated": isolated,
                "ip": ip,
                "adapter": adapter,
                "retention": retention,
                "mac": mac,
                "name": name,
                "applicationId": application_id,
                "deviceProfileId": device_profile_id,
                "deviceType": device_type,
                "reporting": reporting,
                "totals": totals,
                "latest": latest,
                "fields": fields,
            }
        )
        if parent is not UNSET:
            field_dict["parent"] = parent
        if children is not UNSET:
            field_dict["children"] = children

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_adapter_type_0 import DeviceAdapterType0  # noqa: PLC0415
        from ..models.device_children_item import DeviceChildrenItem  # noqa: PLC0415
        from ..models.device_device_type import DeviceDeviceType  # noqa: PLC0415
        from ..models.device_field import DeviceField  # noqa: PLC0415
        from ..models.device_ip_type_0 import DeviceIpType0  # noqa: PLC0415
        from ..models.device_isolated_type_0 import DeviceIsolatedType0  # noqa: PLC0415
        from ..models.device_latest import DeviceLatest  # noqa: PLC0415
        from ..models.device_parent import DeviceParent  # noqa: PLC0415
        from ..models.device_reporting import DeviceReporting  # noqa: PLC0415
        from ..models.device_retention_type_0 import DeviceRetentionType0  # noqa: PLC0415
        from ..models.device_totals import DeviceTotals  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        transport = check_device_transport(d.pop("transport"))

        transports = []
        _transports = d.pop("transports")
        for transports_item_data in _transports:
            transports_item = check_device_transports_item(transports_item_data)

            transports.append(transports_item)

        def _parse_min_rssi(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        min_rssi = _parse_min_rssi(d.pop("minRssi"))

        def _parse_isolated(data: object) -> DeviceIsolatedType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                isolated_type_0 = DeviceIsolatedType0.from_dict(data)

                return isolated_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceIsolatedType0 | None, data)

        isolated = _parse_isolated(d.pop("isolated"))

        def _parse_ip(data: object) -> DeviceIpType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ip_type_0 = DeviceIpType0.from_dict(data)

                return ip_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceIpType0 | None, data)

        ip = _parse_ip(d.pop("ip"))

        def _parse_adapter(data: object) -> DeviceAdapterType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                adapter_type_0 = DeviceAdapterType0.from_dict(data)

                return adapter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceAdapterType0 | None, data)

        adapter = _parse_adapter(d.pop("adapter"))

        def _parse_retention(data: object) -> DeviceRetentionType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                retention_type_0 = DeviceRetentionType0.from_dict(data)

                return retention_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceRetentionType0 | None, data)

        retention = _parse_retention(d.pop("retention"))

        def _parse_mac(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mac = _parse_mac(d.pop("mac"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_application_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        application_id = _parse_application_id(d.pop("applicationId"))

        def _parse_device_profile_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device_profile_id = _parse_device_profile_id(d.pop("deviceProfileId"))

        def _parse_device_type(data: object) -> DeviceDeviceType | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                device_type_type_0 = DeviceDeviceType.from_dict(data)

                return device_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceDeviceType | None, data)

        device_type = _parse_device_type(d.pop("deviceType"))

        reporting = DeviceReporting.from_dict(d.pop("reporting"))

        totals = DeviceTotals.from_dict(d.pop("totals"))

        def _parse_latest(data: object) -> DeviceLatest | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                latest_type_0 = DeviceLatest.from_dict(data)

                return latest_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceLatest | None, data)

        latest = _parse_latest(d.pop("latest"))

        fields = []
        _fields = d.pop("fields")
        for fields_item_data in _fields:
            fields_item = DeviceField.from_dict(fields_item_data)

            fields.append(fields_item)

        def _parse_parent(data: object) -> DeviceParent | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parent_type_0 = DeviceParent.from_dict(data)

                return parent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceParent | None | Unset, data)

        parent = _parse_parent(d.pop("parent", UNSET))

        def _parse_children(data: object) -> list[DeviceChildrenItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                children_type_0 = []
                _children_type_0 = data
                for children_type_0_item_data in _children_type_0:
                    children_type_0_item = DeviceChildrenItem.from_dict(
                        children_type_0_item_data
                    )

                    children_type_0.append(children_type_0_item)

                return children_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeviceChildrenItem] | None | Unset, data)

        children = _parse_children(d.pop("children", UNSET))

        device = cls(
            dev_eui=dev_eui,
            transport=transport,
            transports=transports,
            min_rssi=min_rssi,
            isolated=isolated,
            ip=ip,
            adapter=adapter,
            retention=retention,
            mac=mac,
            name=name,
            application_id=application_id,
            device_profile_id=device_profile_id,
            device_type=device_type,
            reporting=reporting,
            totals=totals,
            latest=latest,
            fields=fields,
            parent=parent,
            children=children,
        )

        device.additional_properties = d
        return device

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

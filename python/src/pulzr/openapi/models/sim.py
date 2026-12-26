from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sim_can_item import SimCanItem, check_sim_can_item
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sim_claim_type_0 import SimClaimType0
    from ..models.sim_connectivity import SimConnectivity
    from ..models.sim_gateway import SimGateway
    from ..models.sim_org import SimOrg


T = TypeVar("T", bound="Sim")


@_attrs_define
class Sim:
    """
    Attributes:
        iccid (str):
        can (list[SimCanItem]):
        status (str | Unset):
        label (None | str | Unset):
        current_quota_mb (float | None | Unset):
        ip_address (None | str | Unset):
        network_id (None | str | Unset):
        org (None | SimOrg | Unset): The organization whose SIM it is. Null only in staff's account-wide list, for a SIM
            that is nobody's.
        connectivity (None | SimConnectivity | Unset): The provider the SIM's network is and what it can do; the console
            offers only the controls named in `capabilities`.
        gateway (None | SimGateway | Unset):
        claim (None | SimClaimType0 | Unset): A third-party device recorded as holding it.
    """

    iccid: str
    can: list[SimCanItem]
    status: str | Unset = UNSET
    label: None | str | Unset = UNSET
    current_quota_mb: float | None | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    network_id: None | str | Unset = UNSET
    org: None | SimOrg | Unset = UNSET
    connectivity: None | SimConnectivity | Unset = UNSET
    gateway: None | SimGateway | Unset = UNSET
    claim: None | SimClaimType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.sim_claim_type_0 import SimClaimType0  # noqa: PLC0415
        from ..models.sim_connectivity import SimConnectivity  # noqa: PLC0415
        from ..models.sim_gateway import SimGateway  # noqa: PLC0415
        from ..models.sim_org import SimOrg  # noqa: PLC0415

        iccid = self.iccid

        can = []
        for can_item_data in self.can:
            can_item: str = can_item_data
            can.append(can_item)

        status = self.status

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        current_quota_mb: float | None | Unset
        if isinstance(self.current_quota_mb, Unset):
            current_quota_mb = UNSET
        else:
            current_quota_mb = self.current_quota_mb

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        network_id: None | str | Unset
        if isinstance(self.network_id, Unset):
            network_id = UNSET
        else:
            network_id = self.network_id

        org: dict[str, Any] | None | Unset
        if isinstance(self.org, Unset):
            org = UNSET
        elif isinstance(self.org, SimOrg):
            org = self.org.to_dict()
        else:
            org = self.org

        connectivity: dict[str, Any] | None | Unset
        if isinstance(self.connectivity, Unset):
            connectivity = UNSET
        elif isinstance(self.connectivity, SimConnectivity):
            connectivity = self.connectivity.to_dict()
        else:
            connectivity = self.connectivity

        gateway: dict[str, Any] | None | Unset
        if isinstance(self.gateway, Unset):
            gateway = UNSET
        elif isinstance(self.gateway, SimGateway):
            gateway = self.gateway.to_dict()
        else:
            gateway = self.gateway

        claim: dict[str, Any] | None | Unset
        if isinstance(self.claim, Unset):
            claim = UNSET
        elif isinstance(self.claim, SimClaimType0):
            claim = self.claim.to_dict()
        else:
            claim = self.claim

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "iccid": iccid,
                "can": can,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if label is not UNSET:
            field_dict["label"] = label
        if current_quota_mb is not UNSET:
            field_dict["currentQuotaMb"] = current_quota_mb
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if network_id is not UNSET:
            field_dict["networkId"] = network_id
        if org is not UNSET:
            field_dict["org"] = org
        if connectivity is not UNSET:
            field_dict["connectivity"] = connectivity
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if claim is not UNSET:
            field_dict["claim"] = claim

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sim_claim_type_0 import SimClaimType0  # noqa: PLC0415
        from ..models.sim_connectivity import SimConnectivity  # noqa: PLC0415
        from ..models.sim_gateway import SimGateway  # noqa: PLC0415
        from ..models.sim_org import SimOrg  # noqa: PLC0415

        d = dict(src_dict)
        iccid = d.pop("iccid")

        can = []
        _can = d.pop("can")
        for can_item_data in _can:
            can_item = check_sim_can_item(can_item_data)

            can.append(can_item)

        status = d.pop("status", UNSET)

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_current_quota_mb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_quota_mb = _parse_current_quota_mb(d.pop("currentQuotaMb", UNSET))

        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ipAddress", UNSET))

        def _parse_network_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        network_id = _parse_network_id(d.pop("networkId", UNSET))

        def _parse_org(data: object) -> None | SimOrg | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                org_type_0 = SimOrg.from_dict(data)

                return org_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SimOrg | Unset, data)

        org = _parse_org(d.pop("org", UNSET))

        def _parse_connectivity(data: object) -> None | SimConnectivity | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                connectivity_type_0 = SimConnectivity.from_dict(data)

                return connectivity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SimConnectivity | Unset, data)

        connectivity = _parse_connectivity(d.pop("connectivity", UNSET))

        def _parse_gateway(data: object) -> None | SimGateway | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gateway_type_0 = SimGateway.from_dict(data)

                return gateway_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SimGateway | Unset, data)

        gateway = _parse_gateway(d.pop("gateway", UNSET))

        def _parse_claim(data: object) -> None | SimClaimType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                claim_type_0 = SimClaimType0.from_dict(data)

                return claim_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SimClaimType0 | Unset, data)

        claim = _parse_claim(d.pop("claim", UNSET))

        sim = cls(
            iccid=iccid,
            can=can,
            status=status,
            label=label,
            current_quota_mb=current_quota_mb,
            ip_address=ip_address,
            network_id=network_id,
            org=org,
            connectivity=connectivity,
            gateway=gateway,
            claim=claim,
        )

        sim.additional_properties = d
        return sim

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

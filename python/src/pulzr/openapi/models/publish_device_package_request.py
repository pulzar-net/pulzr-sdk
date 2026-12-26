from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.publish_device_package_request_dashboards import (
        PublishDevicePackageRequestDashboards,
    )


T = TypeVar("T", bound="PublishDevicePackageRequest")


@_attrs_define
class PublishDevicePackageRequest:
    """
    Attributes:
        device (str | Unset): device.json, as text.
        commands (str | Unset): commands.json, as text. An empty list when absent.
        dashboards (PublishDevicePackageRequestDashboards | Unset): The package's dashboards/<name>.json, by name, as
            text: lowercase letters, digits, - and _, at most 20. Each is checked against the dashboard schema, and one that
            fails refuses the publish. Outside the hash: they replace the revision's, including on a revision already kept.
            Absent, a kept revision keeps its own and a new one takes the deployed revision's.
        decoder (str | Unset): decoder.js, as text, at most 256 KB: the codec of a LAN device behind a gateway (an IP
            camera), which turns its commands into the requests the gateway makes (pulzr-protocol "IP requests"). Outside
            the hash, like dashboards; an empty string removes it.
        deploy (bool | Unset):  Default: True.
        hash_ (str | Unset): A kept revision to deploy, instead of new files.
    """

    device: str | Unset = UNSET
    commands: str | Unset = UNSET
    dashboards: PublishDevicePackageRequestDashboards | Unset = UNSET
    decoder: str | Unset = UNSET
    deploy: bool | Unset = True
    hash_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device

        commands = self.commands

        dashboards: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dashboards, Unset):
            dashboards = self.dashboards.to_dict()

        decoder = self.decoder

        deploy = self.deploy

        hash_ = self.hash_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device is not UNSET:
            field_dict["device"] = device
        if commands is not UNSET:
            field_dict["commands"] = commands
        if dashboards is not UNSET:
            field_dict["dashboards"] = dashboards
        if decoder is not UNSET:
            field_dict["decoder"] = decoder
        if deploy is not UNSET:
            field_dict["deploy"] = deploy
        if hash_ is not UNSET:
            field_dict["hash"] = hash_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.publish_device_package_request_dashboards import (
            PublishDevicePackageRequestDashboards,  # noqa: PLC0415
        )

        d = dict(src_dict)
        device = d.pop("device", UNSET)

        commands = d.pop("commands", UNSET)

        _dashboards = d.pop("dashboards", UNSET)
        dashboards: PublishDevicePackageRequestDashboards | Unset
        if isinstance(_dashboards, Unset):
            dashboards = UNSET
        else:
            dashboards = PublishDevicePackageRequestDashboards.from_dict(_dashboards)

        decoder = d.pop("decoder", UNSET)

        deploy = d.pop("deploy", UNSET)

        hash_ = d.pop("hash", UNSET)

        publish_device_package_request = cls(
            device=device,
            commands=commands,
            dashboards=dashboards,
            decoder=decoder,
            deploy=deploy,
            hash_=hash_,
        )

        publish_device_package_request.additional_properties = d
        return publish_device_package_request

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

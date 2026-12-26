from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provision_lorawan_request_tags import ProvisionLorawanRequestTags


T = TypeVar("T", bound="ProvisionLorawanRequest")


@_attrs_define
class ProvisionLorawanRequest:
    """
    Attributes:
        dev_eui (str):
        app_key (str):
        device_profile (str): Profile id or name.
        join_eui (str | Unset):  Default: '0000000000000000'.
        application (str | Unset): Application id or name. Default the org's `parking` application.
        name (str | Unset): Default the DevEUI.
        tags (ProvisionLorawanRequestTags | Unset):
    """

    dev_eui: str
    app_key: str
    device_profile: str
    join_eui: str | Unset = "0000000000000000"
    application: str | Unset = UNSET
    name: str | Unset = UNSET
    tags: ProvisionLorawanRequestTags | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        app_key = self.app_key

        device_profile = self.device_profile

        join_eui = self.join_eui

        application = self.application

        name = self.name

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "appKey": app_key,
                "deviceProfile": device_profile,
            }
        )
        if join_eui is not UNSET:
            field_dict["joinEui"] = join_eui
        if application is not UNSET:
            field_dict["application"] = application
        if name is not UNSET:
            field_dict["name"] = name
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provision_lorawan_request_tags import ProvisionLorawanRequestTags  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        app_key = d.pop("appKey")

        device_profile = d.pop("deviceProfile")

        join_eui = d.pop("joinEui", UNSET)

        application = d.pop("application", UNSET)

        name = d.pop("name", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: ProvisionLorawanRequestTags | Unset
        if isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = ProvisionLorawanRequestTags.from_dict(_tags)

        provision_lorawan_request = cls(
            dev_eui=dev_eui,
            app_key=app_key,
            device_profile=device_profile,
            join_eui=join_eui,
            application=application,
            name=name,
            tags=tags,
        )

        provision_lorawan_request.additional_properties = d
        return provision_lorawan_request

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

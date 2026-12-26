from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.register_phone_request_apns_env import (
    RegisterPhoneRequestApnsEnv,
    check_register_phone_request_apns_env,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.register_phone_request_capabilities import (
        RegisterPhoneRequestCapabilities,
    )


T = TypeVar("T", bound="RegisterPhoneRequest")


@_attrs_define
class RegisterPhoneRequest:
    """
    Attributes:
        name (str):
        apns_token (str): The APNs device token, hex.
        apns_env (RegisterPhoneRequestApnsEnv):
        bundle_id (Literal['net.pulzr.app']):
        key_pub (str | Unset): The Secure Enclave P-256 key's public half, base64 SPKI DER. Left out when the app has
            made none yet; the phone keeps the key it has.
        capabilities (RegisterPhoneRequestCapabilities | Unset): What the app can do, sent at every launch.
    """

    name: str
    apns_token: str
    apns_env: RegisterPhoneRequestApnsEnv
    bundle_id: Literal["net.pulzr.app"]
    key_pub: str | Unset = UNSET
    capabilities: RegisterPhoneRequestCapabilities | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        apns_token = self.apns_token

        apns_env: str = self.apns_env

        bundle_id = self.bundle_id

        key_pub = self.key_pub

        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "apnsToken": apns_token,
                "apnsEnv": apns_env,
                "bundleId": bundle_id,
            }
        )
        if key_pub is not UNSET:
            field_dict["keyPub"] = key_pub
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.register_phone_request_capabilities import (
            RegisterPhoneRequestCapabilities,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name")

        apns_token = d.pop("apnsToken")

        apns_env = check_register_phone_request_apns_env(d.pop("apnsEnv"))

        bundle_id = cast(Literal["net.pulzr.app"], d.pop("bundleId"))
        if bundle_id != "net.pulzr.app":
            raise ValueError(
                f"bundleId must match const 'net.pulzr.app', got '{bundle_id}'"
            )

        key_pub = d.pop("keyPub", UNSET)

        _capabilities = d.pop("capabilities", UNSET)
        capabilities: RegisterPhoneRequestCapabilities | Unset
        if isinstance(_capabilities, Unset):
            capabilities = UNSET
        else:
            capabilities = RegisterPhoneRequestCapabilities.from_dict(_capabilities)

        register_phone_request = cls(
            name=name,
            apns_token=apns_token,
            apns_env=apns_env,
            bundle_id=bundle_id,
            key_pub=key_pub,
            capabilities=capabilities,
        )

        register_phone_request.additional_properties = d
        return register_phone_request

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

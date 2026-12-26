from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.register_basic_station_gateway_response_auth import (
    RegisterBasicStationGatewayResponseAuth,
    check_register_basic_station_gateway_response_auth,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.basic_station_bundle_versions import BasicStationBundleVersions
    from ..models.register_basic_station_gateway_response_files import (
        RegisterBasicStationGatewayResponseFiles,
    )
    from ..models.register_basic_station_gateway_response_signing_key_type_0 import (
        RegisterBasicStationGatewayResponseSigningKeyType0,
    )


T = TypeVar("T", bound="RegisterBasicStationGatewayResponse")


@_attrs_define
class RegisterBasicStationGatewayResponse:
    """Returned once. The `.key` files hold the token or private key.

    Attributes:
        gateway_id (str | Unset):
        auth (RegisterBasicStationGatewayResponseAuth | Unset):
        cups_uri (str | Unset):
        lns_uri (str | Unset):
        files (RegisterBasicStationGatewayResponseFiles | Unset): File name to contents, as installed on the gateway.
        signing_key (None | RegisterBasicStationGatewayResponseSigningKeyType0 | Unset): sig-0.key, base64, for Pulzr-
            operated gateways only.
        versions (BasicStationBundleVersions | Unset):
        name (str | Unset):
    """

    gateway_id: str | Unset = UNSET
    auth: RegisterBasicStationGatewayResponseAuth | Unset = UNSET
    cups_uri: str | Unset = UNSET
    lns_uri: str | Unset = UNSET
    files: RegisterBasicStationGatewayResponseFiles | Unset = UNSET
    signing_key: None | RegisterBasicStationGatewayResponseSigningKeyType0 | Unset = (
        UNSET
    )
    versions: BasicStationBundleVersions | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.register_basic_station_gateway_response_signing_key_type_0 import (
            RegisterBasicStationGatewayResponseSigningKeyType0,  # noqa: PLC0415
        )

        gateway_id = self.gateway_id

        auth: str | Unset = UNSET
        if not isinstance(self.auth, Unset):
            auth = self.auth

        cups_uri = self.cups_uri

        lns_uri = self.lns_uri

        files: dict[str, Any] | Unset = UNSET
        if not isinstance(self.files, Unset):
            files = self.files.to_dict()

        signing_key: dict[str, Any] | None | Unset
        if isinstance(self.signing_key, Unset):
            signing_key = UNSET
        elif isinstance(
            self.signing_key, RegisterBasicStationGatewayResponseSigningKeyType0
        ):
            signing_key = self.signing_key.to_dict()
        else:
            signing_key = self.signing_key

        versions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.versions, Unset):
            versions = self.versions.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if auth is not UNSET:
            field_dict["auth"] = auth
        if cups_uri is not UNSET:
            field_dict["cupsUri"] = cups_uri
        if lns_uri is not UNSET:
            field_dict["lnsUri"] = lns_uri
        if files is not UNSET:
            field_dict["files"] = files
        if signing_key is not UNSET:
            field_dict["signingKey"] = signing_key
        if versions is not UNSET:
            field_dict["versions"] = versions
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.basic_station_bundle_versions import BasicStationBundleVersions  # noqa: PLC0415
        from ..models.register_basic_station_gateway_response_files import (
            RegisterBasicStationGatewayResponseFiles,  # noqa: PLC0415
        )
        from ..models.register_basic_station_gateway_response_signing_key_type_0 import (
            RegisterBasicStationGatewayResponseSigningKeyType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        _auth = d.pop("auth", UNSET)
        auth: RegisterBasicStationGatewayResponseAuth | Unset
        if isinstance(_auth, Unset):
            auth = UNSET
        else:
            auth = check_register_basic_station_gateway_response_auth(_auth)

        cups_uri = d.pop("cupsUri", UNSET)

        lns_uri = d.pop("lnsUri", UNSET)

        _files = d.pop("files", UNSET)
        files: RegisterBasicStationGatewayResponseFiles | Unset
        if isinstance(_files, Unset):
            files = UNSET
        else:
            files = RegisterBasicStationGatewayResponseFiles.from_dict(_files)

        def _parse_signing_key(
            data: object,
        ) -> None | RegisterBasicStationGatewayResponseSigningKeyType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                signing_key_type_0 = (
                    RegisterBasicStationGatewayResponseSigningKeyType0.from_dict(data)
                )

                return signing_key_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | RegisterBasicStationGatewayResponseSigningKeyType0 | Unset, data
            )

        signing_key = _parse_signing_key(d.pop("signingKey", UNSET))

        _versions = d.pop("versions", UNSET)
        versions: BasicStationBundleVersions | Unset
        if isinstance(_versions, Unset):
            versions = UNSET
        else:
            versions = BasicStationBundleVersions.from_dict(_versions)

        name = d.pop("name", UNSET)

        register_basic_station_gateway_response = cls(
            gateway_id=gateway_id,
            auth=auth,
            cups_uri=cups_uri,
            lns_uri=lns_uri,
            files=files,
            signing_key=signing_key,
            versions=versions,
            name=name,
        )

        register_basic_station_gateway_response.additional_properties = d
        return register_basic_station_gateway_response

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.basic_station_bundle_auth import (
    BasicStationBundleAuth,
    check_basic_station_bundle_auth,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.basic_station_bundle_files import BasicStationBundleFiles
    from ..models.basic_station_bundle_signing_key_type_0 import (
        BasicStationBundleSigningKeyType0,
    )
    from ..models.basic_station_bundle_versions import BasicStationBundleVersions


T = TypeVar("T", bound="BasicStationBundle")


@_attrs_define
class BasicStationBundle:
    """Returned once. The `.key` files hold the token or private key.

    Attributes:
        gateway_id (str | Unset):
        auth (BasicStationBundleAuth | Unset):
        cups_uri (str | Unset):
        lns_uri (str | Unset):
        files (BasicStationBundleFiles | Unset): File name to contents, as installed on the gateway.
        signing_key (BasicStationBundleSigningKeyType0 | None | Unset): sig-0.key, base64, for Pulzr-operated gateways
            only.
        versions (BasicStationBundleVersions | Unset):
    """

    gateway_id: str | Unset = UNSET
    auth: BasicStationBundleAuth | Unset = UNSET
    cups_uri: str | Unset = UNSET
    lns_uri: str | Unset = UNSET
    files: BasicStationBundleFiles | Unset = UNSET
    signing_key: BasicStationBundleSigningKeyType0 | None | Unset = UNSET
    versions: BasicStationBundleVersions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.basic_station_bundle_signing_key_type_0 import (
            BasicStationBundleSigningKeyType0,  # noqa: PLC0415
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
        elif isinstance(self.signing_key, BasicStationBundleSigningKeyType0):
            signing_key = self.signing_key.to_dict()
        else:
            signing_key = self.signing_key

        versions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.versions, Unset):
            versions = self.versions.to_dict()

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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.basic_station_bundle_files import BasicStationBundleFiles  # noqa: PLC0415
        from ..models.basic_station_bundle_signing_key_type_0 import (
            BasicStationBundleSigningKeyType0,  # noqa: PLC0415
        )
        from ..models.basic_station_bundle_versions import BasicStationBundleVersions  # noqa: PLC0415

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        _auth = d.pop("auth", UNSET)
        auth: BasicStationBundleAuth | Unset
        if isinstance(_auth, Unset):
            auth = UNSET
        else:
            auth = check_basic_station_bundle_auth(_auth)

        cups_uri = d.pop("cupsUri", UNSET)

        lns_uri = d.pop("lnsUri", UNSET)

        _files = d.pop("files", UNSET)
        files: BasicStationBundleFiles | Unset
        if isinstance(_files, Unset):
            files = UNSET
        else:
            files = BasicStationBundleFiles.from_dict(_files)

        def _parse_signing_key(
            data: object,
        ) -> BasicStationBundleSigningKeyType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                signing_key_type_0 = BasicStationBundleSigningKeyType0.from_dict(data)

                return signing_key_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BasicStationBundleSigningKeyType0 | None | Unset, data)

        signing_key = _parse_signing_key(d.pop("signingKey", UNSET))

        _versions = d.pop("versions", UNSET)
        versions: BasicStationBundleVersions | Unset
        if isinstance(_versions, Unset):
            versions = UNSET
        else:
            versions = BasicStationBundleVersions.from_dict(_versions)

        basic_station_bundle = cls(
            gateway_id=gateway_id,
            auth=auth,
            cups_uri=cups_uri,
            lns_uri=lns_uri,
            files=files,
            signing_key=signing_key,
            versions=versions,
        )

        basic_station_bundle.additional_properties = d
        return basic_station_bundle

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

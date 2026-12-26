from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_details_battery import RepositoryDetailsBattery
    from ..models.repository_details_dimensions import RepositoryDetailsDimensions
    from ..models.repository_details_msrp import RepositoryDetailsMsrp
    from ..models.repository_details_operating_conditions import (
        RepositoryDetailsOperatingConditions,
    )
    from ..models.repository_details_seller import RepositoryDetailsSeller


T = TypeVar("T", bound="RepositoryDetails")


@_attrs_define
class RepositoryDetails:
    """What the repository says about a device besides its codec. Only the fields its file fills are present.

    Attributes:
        photos (list[str] | Unset): Photo URLs on this API (`/api/v1/device-repo/photos/...`), WebP, no sign-in needed.
        product_url (str | Unset):
        data_sheet_url (str | Unset):
        onboarding_guide_url (str | Unset):
        video_url (str | Unset):
        device_type (str | Unset):
        sensors (list[str] | Unset):
        additional_radios (list[str] | Unset):
        bridge_interfaces (list[str] | Unset):
        dimensions (RepositoryDetailsDimensions | Unset): Millimetres.
        weight (float | Unset): Grams.
        battery (RepositoryDetailsBattery | Unset):
        operating_conditions (RepositoryDetailsOperatingConditions | Unset): Temperature in degrees Celsius, relative
            humidity in percent.
        ip_code (str | Unset):
        regions (list[str] | Unset):
        hardware_versions (list[str] | Unset):
        firmware_versions (list[str] | Unset):
        features (list[str] | Unset):
        key_provisioning (list[str] | Unset):
        key_security (str | Unset):
        firmware_programming (list[str] | Unset):
        msrp (RepositoryDetailsMsrp | Unset): Currency code to price.
        sellers (list[RepositoryDetailsSeller] | Unset):
        compliances (list[str] | Unset):
    """

    photos: list[str] | Unset = UNSET
    product_url: str | Unset = UNSET
    data_sheet_url: str | Unset = UNSET
    onboarding_guide_url: str | Unset = UNSET
    video_url: str | Unset = UNSET
    device_type: str | Unset = UNSET
    sensors: list[str] | Unset = UNSET
    additional_radios: list[str] | Unset = UNSET
    bridge_interfaces: list[str] | Unset = UNSET
    dimensions: RepositoryDetailsDimensions | Unset = UNSET
    weight: float | Unset = UNSET
    battery: RepositoryDetailsBattery | Unset = UNSET
    operating_conditions: RepositoryDetailsOperatingConditions | Unset = UNSET
    ip_code: str | Unset = UNSET
    regions: list[str] | Unset = UNSET
    hardware_versions: list[str] | Unset = UNSET
    firmware_versions: list[str] | Unset = UNSET
    features: list[str] | Unset = UNSET
    key_provisioning: list[str] | Unset = UNSET
    key_security: str | Unset = UNSET
    firmware_programming: list[str] | Unset = UNSET
    msrp: RepositoryDetailsMsrp | Unset = UNSET
    sellers: list[RepositoryDetailsSeller] | Unset = UNSET
    compliances: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        photos: list[str] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = self.photos

        product_url = self.product_url

        data_sheet_url = self.data_sheet_url

        onboarding_guide_url = self.onboarding_guide_url

        video_url = self.video_url

        device_type = self.device_type

        sensors: list[str] | Unset = UNSET
        if not isinstance(self.sensors, Unset):
            sensors = self.sensors

        additional_radios: list[str] | Unset = UNSET
        if not isinstance(self.additional_radios, Unset):
            additional_radios = self.additional_radios

        bridge_interfaces: list[str] | Unset = UNSET
        if not isinstance(self.bridge_interfaces, Unset):
            bridge_interfaces = self.bridge_interfaces

        dimensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dimensions, Unset):
            dimensions = self.dimensions.to_dict()

        weight = self.weight

        battery: dict[str, Any] | Unset = UNSET
        if not isinstance(self.battery, Unset):
            battery = self.battery.to_dict()

        operating_conditions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.operating_conditions, Unset):
            operating_conditions = self.operating_conditions.to_dict()

        ip_code = self.ip_code

        regions: list[str] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = self.regions

        hardware_versions: list[str] | Unset = UNSET
        if not isinstance(self.hardware_versions, Unset):
            hardware_versions = self.hardware_versions

        firmware_versions: list[str] | Unset = UNSET
        if not isinstance(self.firmware_versions, Unset):
            firmware_versions = self.firmware_versions

        features: list[str] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features

        key_provisioning: list[str] | Unset = UNSET
        if not isinstance(self.key_provisioning, Unset):
            key_provisioning = self.key_provisioning

        key_security = self.key_security

        firmware_programming: list[str] | Unset = UNSET
        if not isinstance(self.firmware_programming, Unset):
            firmware_programming = self.firmware_programming

        msrp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.msrp, Unset):
            msrp = self.msrp.to_dict()

        sellers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sellers, Unset):
            sellers = []
            for sellers_item_data in self.sellers:
                sellers_item = sellers_item_data.to_dict()
                sellers.append(sellers_item)

        compliances: list[str] | Unset = UNSET
        if not isinstance(self.compliances, Unset):
            compliances = self.compliances

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if photos is not UNSET:
            field_dict["photos"] = photos
        if product_url is not UNSET:
            field_dict["productUrl"] = product_url
        if data_sheet_url is not UNSET:
            field_dict["dataSheetUrl"] = data_sheet_url
        if onboarding_guide_url is not UNSET:
            field_dict["onboardingGuideUrl"] = onboarding_guide_url
        if video_url is not UNSET:
            field_dict["videoUrl"] = video_url
        if device_type is not UNSET:
            field_dict["deviceType"] = device_type
        if sensors is not UNSET:
            field_dict["sensors"] = sensors
        if additional_radios is not UNSET:
            field_dict["additionalRadios"] = additional_radios
        if bridge_interfaces is not UNSET:
            field_dict["bridgeInterfaces"] = bridge_interfaces
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if weight is not UNSET:
            field_dict["weight"] = weight
        if battery is not UNSET:
            field_dict["battery"] = battery
        if operating_conditions is not UNSET:
            field_dict["operatingConditions"] = operating_conditions
        if ip_code is not UNSET:
            field_dict["ipCode"] = ip_code
        if regions is not UNSET:
            field_dict["regions"] = regions
        if hardware_versions is not UNSET:
            field_dict["hardwareVersions"] = hardware_versions
        if firmware_versions is not UNSET:
            field_dict["firmwareVersions"] = firmware_versions
        if features is not UNSET:
            field_dict["features"] = features
        if key_provisioning is not UNSET:
            field_dict["keyProvisioning"] = key_provisioning
        if key_security is not UNSET:
            field_dict["keySecurity"] = key_security
        if firmware_programming is not UNSET:
            field_dict["firmwareProgramming"] = firmware_programming
        if msrp is not UNSET:
            field_dict["msrp"] = msrp
        if sellers is not UNSET:
            field_dict["sellers"] = sellers
        if compliances is not UNSET:
            field_dict["compliances"] = compliances

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_details_battery import RepositoryDetailsBattery  # noqa: PLC0415
        from ..models.repository_details_dimensions import RepositoryDetailsDimensions  # noqa: PLC0415
        from ..models.repository_details_msrp import RepositoryDetailsMsrp  # noqa: PLC0415
        from ..models.repository_details_operating_conditions import (
            RepositoryDetailsOperatingConditions,  # noqa: PLC0415
        )
        from ..models.repository_details_seller import RepositoryDetailsSeller  # noqa: PLC0415

        d = dict(src_dict)
        photos = cast(list[str], d.pop("photos", UNSET))

        product_url = d.pop("productUrl", UNSET)

        data_sheet_url = d.pop("dataSheetUrl", UNSET)

        onboarding_guide_url = d.pop("onboardingGuideUrl", UNSET)

        video_url = d.pop("videoUrl", UNSET)

        device_type = d.pop("deviceType", UNSET)

        sensors = cast(list[str], d.pop("sensors", UNSET))

        additional_radios = cast(list[str], d.pop("additionalRadios", UNSET))

        bridge_interfaces = cast(list[str], d.pop("bridgeInterfaces", UNSET))

        _dimensions = d.pop("dimensions", UNSET)
        dimensions: RepositoryDetailsDimensions | Unset
        if isinstance(_dimensions, Unset):
            dimensions = UNSET
        else:
            dimensions = RepositoryDetailsDimensions.from_dict(_dimensions)

        weight = d.pop("weight", UNSET)

        _battery = d.pop("battery", UNSET)
        battery: RepositoryDetailsBattery | Unset
        if isinstance(_battery, Unset):
            battery = UNSET
        else:
            battery = RepositoryDetailsBattery.from_dict(_battery)

        _operating_conditions = d.pop("operatingConditions", UNSET)
        operating_conditions: RepositoryDetailsOperatingConditions | Unset
        if isinstance(_operating_conditions, Unset):
            operating_conditions = UNSET
        else:
            operating_conditions = RepositoryDetailsOperatingConditions.from_dict(
                _operating_conditions
            )

        ip_code = d.pop("ipCode", UNSET)

        regions = cast(list[str], d.pop("regions", UNSET))

        hardware_versions = cast(list[str], d.pop("hardwareVersions", UNSET))

        firmware_versions = cast(list[str], d.pop("firmwareVersions", UNSET))

        features = cast(list[str], d.pop("features", UNSET))

        key_provisioning = cast(list[str], d.pop("keyProvisioning", UNSET))

        key_security = d.pop("keySecurity", UNSET)

        firmware_programming = cast(list[str], d.pop("firmwareProgramming", UNSET))

        _msrp = d.pop("msrp", UNSET)
        msrp: RepositoryDetailsMsrp | Unset
        if isinstance(_msrp, Unset):
            msrp = UNSET
        else:
            msrp = RepositoryDetailsMsrp.from_dict(_msrp)

        _sellers = d.pop("sellers", UNSET)
        sellers: list[RepositoryDetailsSeller] | Unset = UNSET
        if _sellers is not UNSET:
            sellers = []
            for sellers_item_data in _sellers:
                sellers_item = RepositoryDetailsSeller.from_dict(sellers_item_data)

                sellers.append(sellers_item)

        compliances = cast(list[str], d.pop("compliances", UNSET))

        repository_details = cls(
            photos=photos,
            product_url=product_url,
            data_sheet_url=data_sheet_url,
            onboarding_guide_url=onboarding_guide_url,
            video_url=video_url,
            device_type=device_type,
            sensors=sensors,
            additional_radios=additional_radios,
            bridge_interfaces=bridge_interfaces,
            dimensions=dimensions,
            weight=weight,
            battery=battery,
            operating_conditions=operating_conditions,
            ip_code=ip_code,
            regions=regions,
            hardware_versions=hardware_versions,
            firmware_versions=firmware_versions,
            features=features,
            key_provisioning=key_provisioning,
            key_security=key_security,
            firmware_programming=firmware_programming,
            msrp=msrp,
            sellers=sellers,
            compliances=compliances,
        )

        repository_details.additional_properties = d
        return repository_details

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

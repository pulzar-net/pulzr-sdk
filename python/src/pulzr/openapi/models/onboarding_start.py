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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_start_catalog import OnboardingStartCatalog


T = TypeVar("T", bound="OnboardingStart")


@_attrs_define
class OnboardingStart:
    """
    Attributes:
        catalog (OnboardingStartCatalog | Unset):
        decoder (Literal['cayenne_lpp'] | Unset): The payload format the board speaks. Needs `vendor` and `model`;
            nothing is generated.
        vendor (str | Unset):
        model (str | Unset):
        datasheet_text (str | Unset):
        datasheet_pdf (str | Unset): Base64, or `{data: <base64>}`.
        datasheet_pdf_filename (str | Unset):
        label_photo (str | Unset): Base64 PNG or JPEG, or `{data: <base64>}`.
    """

    catalog: OnboardingStartCatalog | Unset = UNSET
    decoder: Literal["cayenne_lpp"] | Unset = UNSET
    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    datasheet_text: str | Unset = UNSET
    datasheet_pdf: str | Unset = UNSET
    datasheet_pdf_filename: str | Unset = UNSET
    label_photo: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        catalog: dict[str, Any] | Unset = UNSET
        if not isinstance(self.catalog, Unset):
            catalog = self.catalog.to_dict()

        decoder = self.decoder

        vendor = self.vendor

        model = self.model

        datasheet_text = self.datasheet_text

        datasheet_pdf = self.datasheet_pdf

        datasheet_pdf_filename = self.datasheet_pdf_filename

        label_photo = self.label_photo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if catalog is not UNSET:
            field_dict["catalog"] = catalog
        if decoder is not UNSET:
            field_dict["decoder"] = decoder
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if datasheet_text is not UNSET:
            field_dict["datasheetText"] = datasheet_text
        if datasheet_pdf is not UNSET:
            field_dict["datasheetPdf"] = datasheet_pdf
        if datasheet_pdf_filename is not UNSET:
            field_dict["datasheetPdfFilename"] = datasheet_pdf_filename
        if label_photo is not UNSET:
            field_dict["labelPhoto"] = label_photo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_start_catalog import OnboardingStartCatalog  # noqa: PLC0415

        d = dict(src_dict)
        _catalog = d.pop("catalog", UNSET)
        catalog: OnboardingStartCatalog | Unset
        if isinstance(_catalog, Unset):
            catalog = UNSET
        else:
            catalog = OnboardingStartCatalog.from_dict(_catalog)

        decoder = cast(Literal["cayenne_lpp"] | Unset, d.pop("decoder", UNSET))
        if decoder != "cayenne_lpp" and not isinstance(decoder, Unset):
            raise ValueError(f"decoder must match const 'cayenne_lpp', got '{decoder}'")

        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        datasheet_text = d.pop("datasheetText", UNSET)

        datasheet_pdf = d.pop("datasheetPdf", UNSET)

        datasheet_pdf_filename = d.pop("datasheetPdfFilename", UNSET)

        label_photo = d.pop("labelPhoto", UNSET)

        onboarding_start = cls(
            catalog=catalog,
            decoder=decoder,
            vendor=vendor,
            model=model,
            datasheet_text=datasheet_text,
            datasheet_pdf=datasheet_pdf,
            datasheet_pdf_filename=datasheet_pdf_filename,
            label_photo=label_photo,
        )

        onboarding_start.additional_properties = d
        return onboarding_start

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

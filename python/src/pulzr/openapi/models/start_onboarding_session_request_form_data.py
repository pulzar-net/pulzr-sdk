from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="StartOnboardingSessionRequestFormData")


@_attrs_define
class StartOnboardingSessionRequestFormData:
    """
    Attributes:
        catalog (str | Unset): JSON: {"source": "org|parkeze|repository", "id": "..."}
        vendor (str | Unset):
        model (str | Unset):
        datasheet_text (str | Unset):
        datasheet_pdf (File | Unset):
        datasheet (File | Unset): Same as datasheetPdf.
        label_photo (File | Unset):
    """

    catalog: str | Unset = UNSET
    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    datasheet_text: str | Unset = UNSET
    datasheet_pdf: File | Unset = UNSET
    datasheet: File | Unset = UNSET
    label_photo: File | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        catalog = self.catalog

        vendor = self.vendor

        model = self.model

        datasheet_text = self.datasheet_text

        datasheet_pdf: FileTypes | Unset = UNSET
        if not isinstance(self.datasheet_pdf, Unset):
            datasheet_pdf = self.datasheet_pdf.to_tuple()

        datasheet: FileTypes | Unset = UNSET
        if not isinstance(self.datasheet, Unset):
            datasheet = self.datasheet.to_tuple()

        label_photo: FileTypes | Unset = UNSET
        if not isinstance(self.label_photo, Unset):
            label_photo = self.label_photo.to_tuple()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if catalog is not UNSET:
            field_dict["catalog"] = catalog
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if datasheet_text is not UNSET:
            field_dict["datasheetText"] = datasheet_text
        if datasheet_pdf is not UNSET:
            field_dict["datasheetPdf"] = datasheet_pdf
        if datasheet is not UNSET:
            field_dict["datasheet"] = datasheet
        if label_photo is not UNSET:
            field_dict["labelPhoto"] = label_photo

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.catalog, Unset):
            files.append(("catalog", (None, str(self.catalog).encode(), "text/plain")))

        if not isinstance(self.vendor, Unset):
            files.append(("vendor", (None, str(self.vendor).encode(), "text/plain")))

        if not isinstance(self.model, Unset):
            files.append(("model", (None, str(self.model).encode(), "text/plain")))

        if not isinstance(self.datasheet_text, Unset):
            files.append(
                (
                    "datasheetText",
                    (None, str(self.datasheet_text).encode(), "text/plain"),
                )
            )

        if not isinstance(self.datasheet_pdf, Unset):
            files.append(("datasheetPdf", self.datasheet_pdf.to_tuple()))

        if not isinstance(self.datasheet, Unset):
            files.append(("datasheet", self.datasheet.to_tuple()))

        if not isinstance(self.label_photo, Unset):
            files.append(("labelPhoto", self.label_photo.to_tuple()))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        catalog = d.pop("catalog", UNSET)

        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        datasheet_text = d.pop("datasheetText", UNSET)

        _datasheet_pdf = d.pop("datasheetPdf", UNSET)
        datasheet_pdf: File | Unset
        if isinstance(_datasheet_pdf, Unset):
            datasheet_pdf = UNSET
        else:
            datasheet_pdf = File(payload=BytesIO(_datasheet_pdf))

        _datasheet = d.pop("datasheet", UNSET)
        datasheet: File | Unset
        if isinstance(_datasheet, Unset):
            datasheet = UNSET
        else:
            datasheet = File(payload=BytesIO(_datasheet))

        _label_photo = d.pop("labelPhoto", UNSET)
        label_photo: File | Unset
        if isinstance(_label_photo, Unset):
            label_photo = UNSET
        else:
            label_photo = File(payload=BytesIO(_label_photo))

        start_onboarding_session_request_form_data = cls(
            catalog=catalog,
            vendor=vendor,
            model=model,
            datasheet_text=datasheet_text,
            datasheet_pdf=datasheet_pdf,
            datasheet=datasheet,
            label_photo=label_photo,
        )

        start_onboarding_session_request_form_data.additional_properties = d
        return start_onboarding_session_request_form_data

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.error_lns import ErrorLns
    from ..models.field_model import FieldModel


T = TypeVar("T", bound="ConfigValidationError")


@_attrs_define
class ConfigValidationError:
    """
    Attributes:
        error (str): A sentence for a person.
        details (list[Any] | Unset): Per-field problems, when a body failed validation.
        detail (str | Unset): A second sentence, on a few errors.
        memberships (list[str] | Unset): On 400 "No active organization", the aliases the caller may name in X-Active-
            Org.
        lns (ErrorLns | Unset): When the LNS refused, its own error. Absent when it could not be reached.
        fields (list[FieldModel] | Unset):
    """

    error: str
    details: list[Any] | Unset = UNSET
    detail: str | Unset = UNSET
    memberships: list[str] | Unset = UNSET
    lns: ErrorLns | Unset = UNSET
    fields: list[FieldModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        details: list[Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details

        detail = self.detail

        memberships: list[str] | Unset = UNSET
        if not isinstance(self.memberships, Unset):
            memberships = self.memberships

        lns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.lns, Unset):
            lns = self.lns.to_dict()

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "error": error,
            }
        )
        if details is not UNSET:
            field_dict["details"] = details
        if detail is not UNSET:
            field_dict["detail"] = detail
        if memberships is not UNSET:
            field_dict["memberships"] = memberships
        if lns is not UNSET:
            field_dict["lns"] = lns
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_lns import ErrorLns  # noqa: PLC0415
        from ..models.field_model import FieldModel  # noqa: PLC0415

        d = dict(src_dict)
        error = d.pop("error")

        details = cast(list[Any], d.pop("details", UNSET))

        detail = d.pop("detail", UNSET)

        memberships = cast(list[str], d.pop("memberships", UNSET))

        _lns = d.pop("lns", UNSET)
        lns: ErrorLns | Unset
        if isinstance(_lns, Unset):
            lns = UNSET
        else:
            lns = ErrorLns.from_dict(_lns)

        _fields = d.pop("fields", UNSET)
        fields: list[FieldModel] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = FieldModel.from_dict(fields_item_data)

                fields.append(fields_item)

        config_validation_error = cls(
            error=error,
            details=details,
            detail=detail,
            memberships=memberships,
            lns=lns,
            fields=fields,
        )

        config_validation_error.additional_properties = d
        return config_validation_error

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

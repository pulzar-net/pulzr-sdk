from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.answer_phone_request_request_result import (
        AnswerPhoneRequestRequestResult,
    )


T = TypeVar("T", bound="AnswerPhoneRequestRequest")


@_attrs_define
class AnswerPhoneRequestRequest:
    """
    Attributes:
        phone_id (UUID):
        result (AnswerPhoneRequestRequestResult):
        signature (str | Unset):
    """

    phone_id: UUID
    result: AnswerPhoneRequestRequestResult
    signature: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        phone_id = str(self.phone_id)

        result = self.result.to_dict()

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "phoneId": phone_id,
                "result": result,
            }
        )
        if signature is not UNSET:
            field_dict["signature"] = signature

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.answer_phone_request_request_result import (
            AnswerPhoneRequestRequestResult,  # noqa: PLC0415
        )

        d = dict(src_dict)
        phone_id = UUID(d.pop("phoneId"))

        result = AnswerPhoneRequestRequestResult.from_dict(d.pop("result"))

        signature = d.pop("signature", UNSET)

        answer_phone_request_request = cls(
            phone_id=phone_id,
            result=result,
            signature=signature,
        )

        answer_phone_request_request.additional_properties = d
        return answer_phone_request_request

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

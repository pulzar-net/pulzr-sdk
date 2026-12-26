from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_request_headers import IntegrationRequestHeaders


T = TypeVar("T", bound="IntegrationRequest")


@_attrs_define
class IntegrationRequest:
    """A request as rendered for a person, credentials masked as `****`.

    Attributes:
        method (str | Unset):
        url (str | Unset):
        headers (IntegrationRequestHeaders | Unset):
        body (str | Unset):
        body_bytes (int | Unset):
    """

    method: str | Unset = UNSET
    url: str | Unset = UNSET
    headers: IntegrationRequestHeaders | Unset = UNSET
    body: str | Unset = UNSET
    body_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method = self.method

        url = self.url

        headers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.headers, Unset):
            headers = self.headers.to_dict()

        body = self.body

        body_bytes = self.body_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if method is not UNSET:
            field_dict["method"] = method
        if url is not UNSET:
            field_dict["url"] = url
        if headers is not UNSET:
            field_dict["headers"] = headers
        if body is not UNSET:
            field_dict["body"] = body
        if body_bytes is not UNSET:
            field_dict["bodyBytes"] = body_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_request_headers import IntegrationRequestHeaders  # noqa: PLC0415

        d = dict(src_dict)
        method = d.pop("method", UNSET)

        url = d.pop("url", UNSET)

        _headers = d.pop("headers", UNSET)
        headers: IntegrationRequestHeaders | Unset
        if isinstance(_headers, Unset):
            headers = UNSET
        else:
            headers = IntegrationRequestHeaders.from_dict(_headers)

        body = d.pop("body", UNSET)

        body_bytes = d.pop("bodyBytes", UNSET)

        integration_request = cls(
            method=method,
            url=url,
            headers=headers,
            body=body,
            body_bytes=body_bytes,
        )

        integration_request.additional_properties = d
        return integration_request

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

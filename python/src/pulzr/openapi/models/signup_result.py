from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SignupResult")


@_attrs_define
class SignupResult:
    """
    Attributes:
        alias (str):
        display_name (str):
        org_id (UUID):
        plan (str):
        application_id (None | UUID):
        refresh_token (bool): Always true. Refresh the access token before acting in the new organization.
    """

    alias: str
    display_name: str
    org_id: UUID
    plan: str
    application_id: None | UUID
    refresh_token: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias = self.alias

        display_name = self.display_name

        org_id = str(self.org_id)

        plan = self.plan

        application_id: None | str
        if isinstance(self.application_id, UUID):
            application_id = str(self.application_id)
        else:
            application_id = self.application_id

        refresh_token = self.refresh_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alias": alias,
                "displayName": display_name,
                "orgId": org_id,
                "plan": plan,
                "applicationId": application_id,
                "refreshToken": refresh_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alias = d.pop("alias")

        display_name = d.pop("displayName")

        org_id = UUID(d.pop("orgId"))

        plan = d.pop("plan")

        def _parse_application_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                application_id_type_0 = UUID(data)

                return application_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        application_id = _parse_application_id(d.pop("applicationId"))

        refresh_token = d.pop("refreshToken")

        signup_result = cls(
            alias=alias,
            display_name=display_name,
            org_id=org_id,
            plan=plan,
            application_id=application_id,
            refresh_token=refresh_token,
        )

        signup_result.additional_properties = d
        return signup_result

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

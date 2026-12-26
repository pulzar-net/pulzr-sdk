from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetHealthResponse")


@_attrs_define
class GetHealthResponse:
    """
    Attributes:
        version (str): The monorepo version.
        git_sha (str): `unknown` outside a built image.
        built_at (str): `unknown` outside a built image.
        environment (str):
        status (Literal['ok']):
    """

    version: str
    git_sha: str
    built_at: str
    environment: str
    status: Literal["ok"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        git_sha = self.git_sha

        built_at = self.built_at

        environment = self.environment

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "gitSha": git_sha,
                "builtAt": built_at,
                "environment": environment,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        git_sha = d.pop("gitSha")

        built_at = d.pop("builtAt")

        environment = d.pop("environment")

        status = cast(Literal["ok"], d.pop("status"))
        if status != "ok":
            raise ValueError(f"status must match const 'ok', got '{status}'")

        get_health_response = cls(
            version=version,
            git_sha=git_sha,
            built_at=built_at,
            environment=environment,
            status=status,
        )

        get_health_response.additional_properties = d
        return get_health_response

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

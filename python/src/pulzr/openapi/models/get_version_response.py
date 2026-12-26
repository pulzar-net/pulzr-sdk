from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.lns import Lns


T = TypeVar("T", bound="GetVersionResponse")


@_attrs_define
class GetVersionResponse:
    """
    Attributes:
        version (str): The monorepo version.
        git_sha (str): `unknown` outside a built image.
        built_at (str): `unknown` outside a built image.
        environment (str):
        lns (Lns):
    """

    version: str
    git_sha: str
    built_at: str
    environment: str
    lns: Lns
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        git_sha = self.git_sha

        built_at = self.built_at

        environment = self.environment

        lns = self.lns.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "gitSha": git_sha,
                "builtAt": built_at,
                "environment": environment,
                "lns": lns,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lns import Lns  # noqa: PLC0415

        d = dict(src_dict)
        version = d.pop("version")

        git_sha = d.pop("gitSha")

        built_at = d.pop("builtAt")

        environment = d.pop("environment")

        lns = Lns.from_dict(d.pop("lns"))

        get_version_response = cls(
            version=version,
            git_sha=git_sha,
            built_at=built_at,
            environment=environment,
            lns=lns,
        )

        get_version_response.additional_properties = d
        return get_version_response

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

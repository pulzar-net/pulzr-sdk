from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_device_type_from_git_hub_request_console_edits import (
    CreateDeviceTypeFromGitHubRequestConsoleEdits,
    check_create_device_type_from_git_hub_request_console_edits,
)
from ..models.create_device_type_from_git_hub_request_deploy import (
    CreateDeviceTypeFromGitHubRequestDeploy,
    check_create_device_type_from_git_hub_request_deploy,
)
from ..models.create_device_type_from_git_hub_request_transport import (
    CreateDeviceTypeFromGitHubRequestTransport,
    check_create_device_type_from_git_hub_request_transport,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateDeviceTypeFromGitHubRequest")


@_attrs_define
class CreateDeviceTypeFromGitHubRequest:
    """
    Attributes:
        repo (str): owner/name.
        branch (str):
        transport (CreateDeviceTypeFromGitHubRequestTransport):
        vendor (str):
        model (str):
        path (str | Unset): The directory; empty for the root.
        deploy (CreateDeviceTypeFromGitHubRequestDeploy | Unset): On a push. `auto` for an IP type, `manual` otherwise,
            when omitted.
        console_edits (CreateDeviceTypeFromGitHubRequestConsoleEdits | Unset):  Default: 'refuse'.
    """

    repo: str
    branch: str
    transport: CreateDeviceTypeFromGitHubRequestTransport
    vendor: str
    model: str
    path: str | Unset = UNSET
    deploy: CreateDeviceTypeFromGitHubRequestDeploy | Unset = UNSET
    console_edits: CreateDeviceTypeFromGitHubRequestConsoleEdits | Unset = "refuse"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repo = self.repo

        branch = self.branch

        transport: str = self.transport

        vendor = self.vendor

        model = self.model

        path = self.path

        deploy: str | Unset = UNSET
        if not isinstance(self.deploy, Unset):
            deploy = self.deploy

        console_edits: str | Unset = UNSET
        if not isinstance(self.console_edits, Unset):
            console_edits = self.console_edits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repo": repo,
                "branch": branch,
                "transport": transport,
                "vendor": vendor,
                "model": model,
            }
        )
        if path is not UNSET:
            field_dict["path"] = path
        if deploy is not UNSET:
            field_dict["deploy"] = deploy
        if console_edits is not UNSET:
            field_dict["consoleEdits"] = console_edits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repo = d.pop("repo")

        branch = d.pop("branch")

        transport = check_create_device_type_from_git_hub_request_transport(
            d.pop("transport")
        )

        vendor = d.pop("vendor")

        model = d.pop("model")

        path = d.pop("path", UNSET)

        _deploy = d.pop("deploy", UNSET)
        deploy: CreateDeviceTypeFromGitHubRequestDeploy | Unset
        if isinstance(_deploy, Unset):
            deploy = UNSET
        else:
            deploy = check_create_device_type_from_git_hub_request_deploy(_deploy)

        _console_edits = d.pop("consoleEdits", UNSET)
        console_edits: CreateDeviceTypeFromGitHubRequestConsoleEdits | Unset
        if isinstance(_console_edits, Unset):
            console_edits = UNSET
        else:
            console_edits = check_create_device_type_from_git_hub_request_console_edits(
                _console_edits
            )

        create_device_type_from_git_hub_request = cls(
            repo=repo,
            branch=branch,
            transport=transport,
            vendor=vendor,
            model=model,
            path=path,
            deploy=deploy,
            console_edits=console_edits,
        )

        create_device_type_from_git_hub_request.additional_properties = d
        return create_device_type_from_git_hub_request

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gateway_setting_change_state import (
    GatewaySettingChangeState,
    check_gateway_setting_change_state,
)
from ..models.gateway_setting_change_wait_for import (
    GatewaySettingChangeWaitFor,
    check_gateway_setting_change_wait_for,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_setting_change_after_type_0 import (
        GatewaySettingChangeAfterType0,
    )
    from ..models.gateway_setting_change_before_type_0 import (
        GatewaySettingChangeBeforeType0,
    )
    from ..models.gateway_setting_change_patch import GatewaySettingChangePatch


T = TypeVar("T", bound="GatewaySettingChange")


@_attrs_define
class GatewaySettingChange:
    """One area of one change to a gateway's settings. A secret in `patch` shows only that there was one.

    Attributes:
        id (int | Unset):
        batch (UUID | Unset):
        area (str | Unset):
        os_version (str | Unset):
        patch (GatewaySettingChangePatch | Unset):
        before (GatewaySettingChangeBeforeType0 | None | Unset): What the patch decides, as the gateway was said to have
            it when asked for.
        after (GatewaySettingChangeAfterType0 | None | Unset): The same, read back after the change.
        state (GatewaySettingChangeState | Unset):
        wait_for (GatewaySettingChangeWaitFor | Unset):
        path (None | str | Unset):
        metered (bool | None | Unset):
        over_cellular (bool | Unset):
        requested_by (str | Unset):
        requested_at (datetime.datetime | Unset):
        expires_at (datetime.datetime | Unset):
        started_at (datetime.datetime | None | Unset):
        finished_at (datetime.datetime | None | Unset):
        error (None | str | Unset):
    """

    id: int | Unset = UNSET
    batch: UUID | Unset = UNSET
    area: str | Unset = UNSET
    os_version: str | Unset = UNSET
    patch: GatewaySettingChangePatch | Unset = UNSET
    before: GatewaySettingChangeBeforeType0 | None | Unset = UNSET
    after: GatewaySettingChangeAfterType0 | None | Unset = UNSET
    state: GatewaySettingChangeState | Unset = UNSET
    wait_for: GatewaySettingChangeWaitFor | Unset = UNSET
    path: None | str | Unset = UNSET
    metered: bool | None | Unset = UNSET
    over_cellular: bool | Unset = UNSET
    requested_by: str | Unset = UNSET
    requested_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    finished_at: datetime.datetime | None | Unset = UNSET
    error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gateway_setting_change_after_type_0 import (
            GatewaySettingChangeAfterType0,  # noqa: PLC0415
        )
        from ..models.gateway_setting_change_before_type_0 import (
            GatewaySettingChangeBeforeType0,  # noqa: PLC0415
        )

        id = self.id

        batch: str | Unset = UNSET
        if not isinstance(self.batch, Unset):
            batch = str(self.batch)

        area = self.area

        os_version = self.os_version

        patch: dict[str, Any] | Unset = UNSET
        if not isinstance(self.patch, Unset):
            patch = self.patch.to_dict()

        before: dict[str, Any] | None | Unset
        if isinstance(self.before, Unset):
            before = UNSET
        elif isinstance(self.before, GatewaySettingChangeBeforeType0):
            before = self.before.to_dict()
        else:
            before = self.before

        after: dict[str, Any] | None | Unset
        if isinstance(self.after, Unset):
            after = UNSET
        elif isinstance(self.after, GatewaySettingChangeAfterType0):
            after = self.after.to_dict()
        else:
            after = self.after

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        wait_for: str | Unset = UNSET
        if not isinstance(self.wait_for, Unset):
            wait_for = self.wait_for

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        metered: bool | None | Unset
        if isinstance(self.metered, Unset):
            metered = UNSET
        else:
            metered = self.metered

        over_cellular = self.over_cellular

        requested_by = self.requested_by

        requested_at: str | Unset = UNSET
        if not isinstance(self.requested_at, Unset):
            requested_at = self.requested_at.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        elif isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if batch is not UNSET:
            field_dict["batch"] = batch
        if area is not UNSET:
            field_dict["area"] = area
        if os_version is not UNSET:
            field_dict["osVersion"] = os_version
        if patch is not UNSET:
            field_dict["patch"] = patch
        if before is not UNSET:
            field_dict["before"] = before
        if after is not UNSET:
            field_dict["after"] = after
        if state is not UNSET:
            field_dict["state"] = state
        if wait_for is not UNSET:
            field_dict["waitFor"] = wait_for
        if path is not UNSET:
            field_dict["path"] = path
        if metered is not UNSET:
            field_dict["metered"] = metered
        if over_cellular is not UNSET:
            field_dict["overCellular"] = over_cellular
        if requested_by is not UNSET:
            field_dict["requestedBy"] = requested_by
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_setting_change_after_type_0 import (
            GatewaySettingChangeAfterType0,  # noqa: PLC0415
        )
        from ..models.gateway_setting_change_before_type_0 import (
            GatewaySettingChangeBeforeType0,  # noqa: PLC0415
        )
        from ..models.gateway_setting_change_patch import GatewaySettingChangePatch  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _batch = d.pop("batch", UNSET)
        batch: UUID | Unset
        if isinstance(_batch, Unset):
            batch = UNSET
        else:
            batch = UUID(_batch)

        area = d.pop("area", UNSET)

        os_version = d.pop("osVersion", UNSET)

        _patch = d.pop("patch", UNSET)
        patch: GatewaySettingChangePatch | Unset
        if isinstance(_patch, Unset):
            patch = UNSET
        else:
            patch = GatewaySettingChangePatch.from_dict(_patch)

        def _parse_before(
            data: object,
        ) -> GatewaySettingChangeBeforeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                before_type_0 = GatewaySettingChangeBeforeType0.from_dict(data)

                return before_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewaySettingChangeBeforeType0 | None | Unset, data)

        before = _parse_before(d.pop("before", UNSET))

        def _parse_after(data: object) -> GatewaySettingChangeAfterType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                after_type_0 = GatewaySettingChangeAfterType0.from_dict(data)

                return after_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewaySettingChangeAfterType0 | None | Unset, data)

        after = _parse_after(d.pop("after", UNSET))

        _state = d.pop("state", UNSET)
        state: GatewaySettingChangeState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_gateway_setting_change_state(_state)

        _wait_for = d.pop("waitFor", UNSET)
        wait_for: GatewaySettingChangeWaitFor | Unset
        if isinstance(_wait_for, Unset):
            wait_for = UNSET
        else:
            wait_for = check_gateway_setting_change_wait_for(_wait_for)

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        def _parse_metered(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        metered = _parse_metered(d.pop("metered", UNSET))

        over_cellular = d.pop("overCellular", UNSET)

        requested_by = d.pop("requestedBy", UNSET)

        _requested_at = d.pop("requestedAt", UNSET)
        requested_at: datetime.datetime | Unset
        if isinstance(_requested_at, Unset):
            requested_at = UNSET
        else:
            requested_at = datetime.datetime.fromisoformat(_requested_at)

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))

        def _parse_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finished_at = _parse_finished_at(d.pop("finishedAt", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        gateway_setting_change = cls(
            id=id,
            batch=batch,
            area=area,
            os_version=os_version,
            patch=patch,
            before=before,
            after=after,
            state=state,
            wait_for=wait_for,
            path=path,
            metered=metered,
            over_cellular=over_cellular,
            requested_by=requested_by,
            requested_at=requested_at,
            expires_at=expires_at,
            started_at=started_at,
            finished_at=finished_at,
            error=error,
        )

        gateway_setting_change.additional_properties = d
        return gateway_setting_change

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

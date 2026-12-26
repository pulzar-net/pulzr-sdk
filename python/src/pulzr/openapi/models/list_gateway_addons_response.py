from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_gateway_addons_response_addon import (
        ListGatewayAddonsResponseAddon,
    )
    from ..models.list_gateway_addons_response_job_type_0 import (
        ListGatewayAddonsResponseJobType0,
    )
    from ..models.list_gateway_addons_response_lock_type_0 import (
        ListGatewayAddonsResponseLockType0,
    )
    from ..models.list_gateway_addons_response_modem import (
        ListGatewayAddonsResponseModem,
    )


T = TypeVar("T", bound="ListGatewayAddonsResponse")


@_attrs_define
class ListGatewayAddonsResponse:
    """
    Attributes:
        supported (bool | Unset): The firmware has add-ons at all.
        tag (None | str | Unset):
        catalog_error (None | str | Unset):
        addons (list[ListGatewayAddonsResponseAddon] | Unset):
        modems (list[ListGatewayAddonsResponseModem] | Unset): The cellular modems plugged into the gateway's USB ports,
            as it last reported them (`radios.modems`). On a board where cellular is the pulzr-cellular add-on, a modem here
            without it is what the add-on is offered for.
        path (None | str | Unset):
        metered (bool | None | Unset):
        job (ListGatewayAddonsResponseJobType0 | None | Unset):
        lock (ListGatewayAddonsResponseLockType0 | None | Unset):
    """

    supported: bool | Unset = UNSET
    tag: None | str | Unset = UNSET
    catalog_error: None | str | Unset = UNSET
    addons: list[ListGatewayAddonsResponseAddon] | Unset = UNSET
    modems: list[ListGatewayAddonsResponseModem] | Unset = UNSET
    path: None | str | Unset = UNSET
    metered: bool | None | Unset = UNSET
    job: ListGatewayAddonsResponseJobType0 | None | Unset = UNSET
    lock: ListGatewayAddonsResponseLockType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_gateway_addons_response_job_type_0 import (
            ListGatewayAddonsResponseJobType0,  # noqa: PLC0415
        )
        from ..models.list_gateway_addons_response_lock_type_0 import (
            ListGatewayAddonsResponseLockType0,  # noqa: PLC0415
        )

        supported = self.supported

        tag: None | str | Unset
        if isinstance(self.tag, Unset):
            tag = UNSET
        else:
            tag = self.tag

        catalog_error: None | str | Unset
        if isinstance(self.catalog_error, Unset):
            catalog_error = UNSET
        else:
            catalog_error = self.catalog_error

        addons: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.addons, Unset):
            addons = []
            for addons_item_data in self.addons:
                addons_item = addons_item_data.to_dict()
                addons.append(addons_item)

        modems: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.modems, Unset):
            modems = []
            for modems_item_data in self.modems:
                modems_item = modems_item_data.to_dict()
                modems.append(modems_item)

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

        job: dict[str, Any] | None | Unset
        if isinstance(self.job, Unset):
            job = UNSET
        elif isinstance(self.job, ListGatewayAddonsResponseJobType0):
            job = self.job.to_dict()
        else:
            job = self.job

        lock: dict[str, Any] | None | Unset
        if isinstance(self.lock, Unset):
            lock = UNSET
        elif isinstance(self.lock, ListGatewayAddonsResponseLockType0):
            lock = self.lock.to_dict()
        else:
            lock = self.lock

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supported is not UNSET:
            field_dict["supported"] = supported
        if tag is not UNSET:
            field_dict["tag"] = tag
        if catalog_error is not UNSET:
            field_dict["catalogError"] = catalog_error
        if addons is not UNSET:
            field_dict["addons"] = addons
        if modems is not UNSET:
            field_dict["modems"] = modems
        if path is not UNSET:
            field_dict["path"] = path
        if metered is not UNSET:
            field_dict["metered"] = metered
        if job is not UNSET:
            field_dict["job"] = job
        if lock is not UNSET:
            field_dict["lock"] = lock

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_gateway_addons_response_addon import (
            ListGatewayAddonsResponseAddon,  # noqa: PLC0415
        )
        from ..models.list_gateway_addons_response_job_type_0 import (
            ListGatewayAddonsResponseJobType0,  # noqa: PLC0415
        )
        from ..models.list_gateway_addons_response_lock_type_0 import (
            ListGatewayAddonsResponseLockType0,  # noqa: PLC0415
        )
        from ..models.list_gateway_addons_response_modem import (
            ListGatewayAddonsResponseModem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        supported = d.pop("supported", UNSET)

        def _parse_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag = _parse_tag(d.pop("tag", UNSET))

        def _parse_catalog_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        catalog_error = _parse_catalog_error(d.pop("catalogError", UNSET))

        _addons = d.pop("addons", UNSET)
        addons: list[ListGatewayAddonsResponseAddon] | Unset = UNSET
        if _addons is not UNSET:
            addons = []
            for addons_item_data in _addons:
                addons_item = ListGatewayAddonsResponseAddon.from_dict(addons_item_data)

                addons.append(addons_item)

        _modems = d.pop("modems", UNSET)
        modems: list[ListGatewayAddonsResponseModem] | Unset = UNSET
        if _modems is not UNSET:
            modems = []
            for modems_item_data in _modems:
                modems_item = ListGatewayAddonsResponseModem.from_dict(modems_item_data)

                modems.append(modems_item)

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

        def _parse_job(
            data: object,
        ) -> ListGatewayAddonsResponseJobType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_type_0 = ListGatewayAddonsResponseJobType0.from_dict(data)

                return job_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListGatewayAddonsResponseJobType0 | None | Unset, data)

        job = _parse_job(d.pop("job", UNSET))

        def _parse_lock(
            data: object,
        ) -> ListGatewayAddonsResponseLockType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lock_type_0 = ListGatewayAddonsResponseLockType0.from_dict(data)

                return lock_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListGatewayAddonsResponseLockType0 | None | Unset, data)

        lock = _parse_lock(d.pop("lock", UNSET))

        list_gateway_addons_response = cls(
            supported=supported,
            tag=tag,
            catalog_error=catalog_error,
            addons=addons,
            modems=modems,
            path=path,
            metered=metered,
            job=job,
            lock=lock,
        )

        list_gateway_addons_response.additional_properties = d
        return list_gateway_addons_response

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

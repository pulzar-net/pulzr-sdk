from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.basic_station_status_auth import (
    BasicStationStatusAuth,
    check_basic_station_status_auth,
)
from ..models.basic_station_status_operator import (
    BasicStationStatusOperator,
    check_basic_station_status_operator,
)
from ..models.basic_station_status_state import (
    BasicStationStatusState,
    check_basic_station_status_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.basic_station_status_connection import BasicStationStatusConnection
    from ..models.basic_station_status_credentials import BasicStationStatusCredentials
    from ..models.basic_station_status_firmware_type_0 import (
        BasicStationStatusFirmwareType0,
    )
    from ..models.basic_station_status_rotation import BasicStationStatusRotation
    from ..models.basic_station_status_station import BasicStationStatusStation


T = TypeVar("T", bound="BasicStationStatus")


@_attrs_define
class BasicStationStatus:
    """
    Attributes:
        gateway_id (str | Unset):
        operator (BasicStationStatusOperator | Unset):
        auth (BasicStationStatusAuth | Unset):
        state (BasicStationStatusState | Unset):
        cups_uri (str | Unset):
        lns_uri (str | Unset):
        connection (BasicStationStatusConnection | Unset):
        last_check_in (datetime.datetime | None | Unset):
        station (BasicStationStatusStation | None | Unset):
        credentials (BasicStationStatusCredentials | Unset):
        rotation (BasicStationStatusRotation | None | Unset):
        revoked_at (datetime.datetime | None | Unset):
        firmware (BasicStationStatusFirmwareType0 | None | Unset): Pulzr-operated gateways only.
    """

    gateway_id: str | Unset = UNSET
    operator: BasicStationStatusOperator | Unset = UNSET
    auth: BasicStationStatusAuth | Unset = UNSET
    state: BasicStationStatusState | Unset = UNSET
    cups_uri: str | Unset = UNSET
    lns_uri: str | Unset = UNSET
    connection: BasicStationStatusConnection | Unset = UNSET
    last_check_in: datetime.datetime | None | Unset = UNSET
    station: BasicStationStatusStation | None | Unset = UNSET
    credentials: BasicStationStatusCredentials | Unset = UNSET
    rotation: BasicStationStatusRotation | None | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    firmware: BasicStationStatusFirmwareType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.basic_station_status_firmware_type_0 import (
            BasicStationStatusFirmwareType0,  # noqa: PLC0415
        )
        from ..models.basic_station_status_rotation import BasicStationStatusRotation  # noqa: PLC0415
        from ..models.basic_station_status_station import BasicStationStatusStation  # noqa: PLC0415

        gateway_id = self.gateway_id

        operator: str | Unset = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator

        auth: str | Unset = UNSET
        if not isinstance(self.auth, Unset):
            auth = self.auth

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        cups_uri = self.cups_uri

        lns_uri = self.lns_uri

        connection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connection, Unset):
            connection = self.connection.to_dict()

        last_check_in: None | str | Unset
        if isinstance(self.last_check_in, Unset):
            last_check_in = UNSET
        elif isinstance(self.last_check_in, datetime.datetime):
            last_check_in = self.last_check_in.isoformat()
        else:
            last_check_in = self.last_check_in

        station: dict[str, Any] | None | Unset
        if isinstance(self.station, Unset):
            station = UNSET
        elif isinstance(self.station, BasicStationStatusStation):
            station = self.station.to_dict()
        else:
            station = self.station

        credentials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credentials, Unset):
            credentials = self.credentials.to_dict()

        rotation: dict[str, Any] | None | Unset
        if isinstance(self.rotation, Unset):
            rotation = UNSET
        elif isinstance(self.rotation, BasicStationStatusRotation):
            rotation = self.rotation.to_dict()
        else:
            rotation = self.rotation

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        firmware: dict[str, Any] | None | Unset
        if isinstance(self.firmware, Unset):
            firmware = UNSET
        elif isinstance(self.firmware, BasicStationStatusFirmwareType0):
            firmware = self.firmware.to_dict()
        else:
            firmware = self.firmware

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if operator is not UNSET:
            field_dict["operator"] = operator
        if auth is not UNSET:
            field_dict["auth"] = auth
        if state is not UNSET:
            field_dict["state"] = state
        if cups_uri is not UNSET:
            field_dict["cupsUri"] = cups_uri
        if lns_uri is not UNSET:
            field_dict["lnsUri"] = lns_uri
        if connection is not UNSET:
            field_dict["connection"] = connection
        if last_check_in is not UNSET:
            field_dict["lastCheckIn"] = last_check_in
        if station is not UNSET:
            field_dict["station"] = station
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
        if rotation is not UNSET:
            field_dict["rotation"] = rotation
        if revoked_at is not UNSET:
            field_dict["revokedAt"] = revoked_at
        if firmware is not UNSET:
            field_dict["firmware"] = firmware

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.basic_station_status_connection import (
            BasicStationStatusConnection,  # noqa: PLC0415
        )
        from ..models.basic_station_status_credentials import (
            BasicStationStatusCredentials,  # noqa: PLC0415
        )
        from ..models.basic_station_status_firmware_type_0 import (
            BasicStationStatusFirmwareType0,  # noqa: PLC0415
        )
        from ..models.basic_station_status_rotation import BasicStationStatusRotation  # noqa: PLC0415
        from ..models.basic_station_status_station import BasicStationStatusStation  # noqa: PLC0415

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        _operator = d.pop("operator", UNSET)
        operator: BasicStationStatusOperator | Unset
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = check_basic_station_status_operator(_operator)

        _auth = d.pop("auth", UNSET)
        auth: BasicStationStatusAuth | Unset
        if isinstance(_auth, Unset):
            auth = UNSET
        else:
            auth = check_basic_station_status_auth(_auth)

        _state = d.pop("state", UNSET)
        state: BasicStationStatusState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_basic_station_status_state(_state)

        cups_uri = d.pop("cupsUri", UNSET)

        lns_uri = d.pop("lnsUri", UNSET)

        _connection = d.pop("connection", UNSET)
        connection: BasicStationStatusConnection | Unset
        if isinstance(_connection, Unset):
            connection = UNSET
        else:
            connection = BasicStationStatusConnection.from_dict(_connection)

        def _parse_last_check_in(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_check_in_type_0 = datetime.datetime.fromisoformat(data)

                return last_check_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_check_in = _parse_last_check_in(d.pop("lastCheckIn", UNSET))

        def _parse_station(data: object) -> BasicStationStatusStation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                station_type_0 = BasicStationStatusStation.from_dict(data)

                return station_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BasicStationStatusStation | None | Unset, data)

        station = _parse_station(d.pop("station", UNSET))

        _credentials = d.pop("credentials", UNSET)
        credentials: BasicStationStatusCredentials | Unset
        if isinstance(_credentials, Unset):
            credentials = UNSET
        else:
            credentials = BasicStationStatusCredentials.from_dict(_credentials)

        def _parse_rotation(data: object) -> BasicStationStatusRotation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rotation_type_0 = BasicStationStatusRotation.from_dict(data)

                return rotation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BasicStationStatusRotation | None | Unset, data)

        rotation = _parse_rotation(d.pop("rotation", UNSET))

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revokedAt", UNSET))

        def _parse_firmware(
            data: object,
        ) -> BasicStationStatusFirmwareType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                firmware_type_0 = BasicStationStatusFirmwareType0.from_dict(data)

                return firmware_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BasicStationStatusFirmwareType0 | None | Unset, data)

        firmware = _parse_firmware(d.pop("firmware", UNSET))

        basic_station_status = cls(
            gateway_id=gateway_id,
            operator=operator,
            auth=auth,
            state=state,
            cups_uri=cups_uri,
            lns_uri=lns_uri,
            connection=connection,
            last_check_in=last_check_in,
            station=station,
            credentials=credentials,
            rotation=rotation,
            revoked_at=revoked_at,
            firmware=firmware,
        )

        basic_station_status.additional_properties = d
        return basic_station_status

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

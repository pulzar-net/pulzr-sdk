from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.onboarding_session_source_type_0 import (
    OnboardingSessionSourceType0,
    check_onboarding_session_source_type_0,
)
from ..models.onboarding_session_status import (
    OnboardingSessionStatus,
    check_onboarding_session_status,
)
from ..models.onboarding_session_transport_type_0 import (
    OnboardingSessionTransportType0,
    check_onboarding_session_transport_type_0,
)

if TYPE_CHECKING:
    from ..models.lorawan_settings import LorawanSettings
    from ..models.onboarding_codec import OnboardingCodec
    from ..models.onboarding_session_catalog import OnboardingSessionCatalog
    from ..models.onboarding_session_identity_type_0 import (
        OnboardingSessionIdentityType0,
    )
    from ..models.onboarding_session_repair_round import OnboardingSessionRepairRound
    from ..models.onboarding_session_timeline_item import OnboardingSessionTimelineItem
    from ..models.onboarding_session_verification import OnboardingSessionVerification


T = TypeVar("T", bound="OnboardingSession")


@_attrs_define
class OnboardingSession:
    """
    Attributes:
        id (UUID):
        status (OnboardingSessionStatus): `identifying` (what is it), `generating` (writing a decoder), `verifying`
            (running its vectors; up to three
            repair rounds), `ready` (a person must accept it), `deploying`, `registering` (add devices),
            `waiting_for_uplink`, `live` (first decoded uplink seen). `failed` and `abandoned` are final.
        failure (None | str): Why it failed, or why the last accept did not deploy.
        vendor (None | str):
        model (None | str):
        transport (None | OnboardingSessionTransportType0):
        source (None | OnboardingSessionSourceType0):
        catalog (None | OnboardingSessionCatalog):
        identity (None | OnboardingSessionIdentityType0): What the model read off the datasheet or label.
        lorawan (LorawanSettings | None):
        codec (None | OnboardingCodec):
        verification (None | OnboardingSessionVerification):
        repair_rounds (list[OnboardingSessionRepairRound]):
        device_type_id (None | UUID):
        device_profile_id (None | UUID):
        datasheet_id (None | UUID):
        has_datasheet (bool):
        codec_commit (None | str):
        timeline (list[OnboardingSessionTimelineItem]):
        devices (list[str]): EUIs (or MACs) registered through this session.
        created_by (str):
        started_at (datetime.datetime):
        updated_at (datetime.datetime):
        registered_at (datetime.datetime | None):
        first_join_at (datetime.datetime | None):
        first_uplink_at (datetime.datetime | None):
        seconds_to_first_uplink (float | None): From start to the first decoded uplink.
    """

    id: UUID
    status: OnboardingSessionStatus
    failure: None | str
    vendor: None | str
    model: None | str
    transport: None | OnboardingSessionTransportType0
    source: None | OnboardingSessionSourceType0
    catalog: None | OnboardingSessionCatalog
    identity: None | OnboardingSessionIdentityType0
    lorawan: LorawanSettings | None
    codec: None | OnboardingCodec
    verification: None | OnboardingSessionVerification
    repair_rounds: list[OnboardingSessionRepairRound]
    device_type_id: None | UUID
    device_profile_id: None | UUID
    datasheet_id: None | UUID
    has_datasheet: bool
    codec_commit: None | str
    timeline: list[OnboardingSessionTimelineItem]
    devices: list[str]
    created_by: str
    started_at: datetime.datetime
    updated_at: datetime.datetime
    registered_at: datetime.datetime | None
    first_join_at: datetime.datetime | None
    first_uplink_at: datetime.datetime | None
    seconds_to_first_uplink: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.lorawan_settings import LorawanSettings  # noqa: PLC0415
        from ..models.onboarding_codec import OnboardingCodec  # noqa: PLC0415
        from ..models.onboarding_session_catalog import OnboardingSessionCatalog  # noqa: PLC0415
        from ..models.onboarding_session_identity_type_0 import (
            OnboardingSessionIdentityType0,  # noqa: PLC0415
        )
        from ..models.onboarding_session_verification import (
            OnboardingSessionVerification,  # noqa: PLC0415
        )

        id = str(self.id)

        status: str = self.status

        failure: None | str
        failure = self.failure

        vendor: None | str
        vendor = self.vendor

        model: None | str
        model = self.model

        transport: None | str
        if isinstance(self.transport, str):
            transport = self.transport
        else:
            transport = self.transport

        source: None | str
        if isinstance(self.source, str):
            source = self.source
        else:
            source = self.source

        catalog: dict[str, Any] | None
        if isinstance(self.catalog, OnboardingSessionCatalog):
            catalog = self.catalog.to_dict()
        else:
            catalog = self.catalog

        identity: dict[str, Any] | None
        if isinstance(self.identity, OnboardingSessionIdentityType0):
            identity = self.identity.to_dict()
        else:
            identity = self.identity

        lorawan: dict[str, Any] | None
        if isinstance(self.lorawan, LorawanSettings):
            lorawan = self.lorawan.to_dict()
        else:
            lorawan = self.lorawan

        codec: dict[str, Any] | None
        if isinstance(self.codec, OnboardingCodec):
            codec = self.codec.to_dict()
        else:
            codec = self.codec

        verification: dict[str, Any] | None
        if isinstance(self.verification, OnboardingSessionVerification):
            verification = self.verification.to_dict()
        else:
            verification = self.verification

        repair_rounds = []
        for repair_rounds_item_data in self.repair_rounds:
            repair_rounds_item = repair_rounds_item_data.to_dict()
            repair_rounds.append(repair_rounds_item)

        device_type_id: None | str
        if isinstance(self.device_type_id, UUID):
            device_type_id = str(self.device_type_id)
        else:
            device_type_id = self.device_type_id

        device_profile_id: None | str
        if isinstance(self.device_profile_id, UUID):
            device_profile_id = str(self.device_profile_id)
        else:
            device_profile_id = self.device_profile_id

        datasheet_id: None | str
        if isinstance(self.datasheet_id, UUID):
            datasheet_id = str(self.datasheet_id)
        else:
            datasheet_id = self.datasheet_id

        has_datasheet = self.has_datasheet

        codec_commit: None | str
        codec_commit = self.codec_commit

        timeline = []
        for timeline_item_data in self.timeline:
            timeline_item = timeline_item_data.to_dict()
            timeline.append(timeline_item)

        devices = self.devices

        created_by = self.created_by

        started_at = self.started_at.isoformat()

        updated_at = self.updated_at.isoformat()

        registered_at: None | str
        if isinstance(self.registered_at, datetime.datetime):
            registered_at = self.registered_at.isoformat()
        else:
            registered_at = self.registered_at

        first_join_at: None | str
        if isinstance(self.first_join_at, datetime.datetime):
            first_join_at = self.first_join_at.isoformat()
        else:
            first_join_at = self.first_join_at

        first_uplink_at: None | str
        if isinstance(self.first_uplink_at, datetime.datetime):
            first_uplink_at = self.first_uplink_at.isoformat()
        else:
            first_uplink_at = self.first_uplink_at

        seconds_to_first_uplink: float | None
        seconds_to_first_uplink = self.seconds_to_first_uplink

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "failure": failure,
                "vendor": vendor,
                "model": model,
                "transport": transport,
                "source": source,
                "catalog": catalog,
                "identity": identity,
                "lorawan": lorawan,
                "codec": codec,
                "verification": verification,
                "repairRounds": repair_rounds,
                "deviceTypeId": device_type_id,
                "deviceProfileId": device_profile_id,
                "datasheetId": datasheet_id,
                "hasDatasheet": has_datasheet,
                "codecCommit": codec_commit,
                "timeline": timeline,
                "devices": devices,
                "createdBy": created_by,
                "startedAt": started_at,
                "updatedAt": updated_at,
                "registeredAt": registered_at,
                "firstJoinAt": first_join_at,
                "firstUplinkAt": first_uplink_at,
                "secondsToFirstUplink": seconds_to_first_uplink,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lorawan_settings import LorawanSettings  # noqa: PLC0415
        from ..models.onboarding_codec import OnboardingCodec  # noqa: PLC0415
        from ..models.onboarding_session_catalog import OnboardingSessionCatalog  # noqa: PLC0415
        from ..models.onboarding_session_identity_type_0 import (
            OnboardingSessionIdentityType0,  # noqa: PLC0415
        )
        from ..models.onboarding_session_repair_round import (
            OnboardingSessionRepairRound,  # noqa: PLC0415
        )
        from ..models.onboarding_session_timeline_item import (
            OnboardingSessionTimelineItem,  # noqa: PLC0415
        )
        from ..models.onboarding_session_verification import (
            OnboardingSessionVerification,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = check_onboarding_session_status(d.pop("status"))

        def _parse_failure(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        failure = _parse_failure(d.pop("failure"))

        def _parse_vendor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        vendor = _parse_vendor(d.pop("vendor"))

        def _parse_model(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        model = _parse_model(d.pop("model"))

        def _parse_transport(data: object) -> None | OnboardingSessionTransportType0:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                transport_type_0 = check_onboarding_session_transport_type_0(data)

                return transport_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingSessionTransportType0, data)

        transport = _parse_transport(d.pop("transport"))

        def _parse_source(data: object) -> None | OnboardingSessionSourceType0:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_0 = check_onboarding_session_source_type_0(data)

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingSessionSourceType0, data)

        source = _parse_source(d.pop("source"))

        def _parse_catalog(data: object) -> None | OnboardingSessionCatalog:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                catalog_type_0 = OnboardingSessionCatalog.from_dict(data)

                return catalog_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingSessionCatalog, data)

        catalog = _parse_catalog(d.pop("catalog"))

        def _parse_identity(data: object) -> None | OnboardingSessionIdentityType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                identity_type_0 = OnboardingSessionIdentityType0.from_dict(data)

                return identity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingSessionIdentityType0, data)

        identity = _parse_identity(d.pop("identity"))

        def _parse_lorawan(data: object) -> LorawanSettings | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lorawan_type_0 = LorawanSettings.from_dict(data)

                return lorawan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LorawanSettings | None, data)

        lorawan = _parse_lorawan(d.pop("lorawan"))

        def _parse_codec(data: object) -> None | OnboardingCodec:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                codec_type_0 = OnboardingCodec.from_dict(data)

                return codec_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingCodec, data)

        codec = _parse_codec(d.pop("codec"))

        def _parse_verification(data: object) -> None | OnboardingSessionVerification:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                verification_type_0 = OnboardingSessionVerification.from_dict(data)

                return verification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingSessionVerification, data)

        verification = _parse_verification(d.pop("verification"))

        repair_rounds = []
        _repair_rounds = d.pop("repairRounds")
        for repair_rounds_item_data in _repair_rounds:
            repair_rounds_item = OnboardingSessionRepairRound.from_dict(
                repair_rounds_item_data
            )

            repair_rounds.append(repair_rounds_item)

        def _parse_device_type_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                device_type_id_type_0 = UUID(data)

                return device_type_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId"))

        def _parse_device_profile_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                device_profile_id_type_0 = UUID(data)

                return device_profile_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        device_profile_id = _parse_device_profile_id(d.pop("deviceProfileId"))

        def _parse_datasheet_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                datasheet_id_type_0 = UUID(data)

                return datasheet_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        datasheet_id = _parse_datasheet_id(d.pop("datasheetId"))

        has_datasheet = d.pop("hasDatasheet")

        def _parse_codec_commit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        codec_commit = _parse_codec_commit(d.pop("codecCommit"))

        timeline = []
        _timeline = d.pop("timeline")
        for timeline_item_data in _timeline:
            timeline_item = OnboardingSessionTimelineItem.from_dict(timeline_item_data)

            timeline.append(timeline_item)

        devices = cast(list[str], d.pop("devices"))

        created_by = d.pop("createdBy")

        started_at = datetime.datetime.fromisoformat(d.pop("startedAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        def _parse_registered_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                registered_at_type_0 = datetime.datetime.fromisoformat(data)

                return registered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        registered_at = _parse_registered_at(d.pop("registeredAt"))

        def _parse_first_join_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_join_at_type_0 = datetime.datetime.fromisoformat(data)

                return first_join_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_join_at = _parse_first_join_at(d.pop("firstJoinAt"))

        def _parse_first_uplink_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_uplink_at_type_0 = datetime.datetime.fromisoformat(data)

                return first_uplink_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_uplink_at = _parse_first_uplink_at(d.pop("firstUplinkAt"))

        def _parse_seconds_to_first_uplink(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        seconds_to_first_uplink = _parse_seconds_to_first_uplink(
            d.pop("secondsToFirstUplink")
        )

        onboarding_session = cls(
            id=id,
            status=status,
            failure=failure,
            vendor=vendor,
            model=model,
            transport=transport,
            source=source,
            catalog=catalog,
            identity=identity,
            lorawan=lorawan,
            codec=codec,
            verification=verification,
            repair_rounds=repair_rounds,
            device_type_id=device_type_id,
            device_profile_id=device_profile_id,
            datasheet_id=datasheet_id,
            has_datasheet=has_datasheet,
            codec_commit=codec_commit,
            timeline=timeline,
            devices=devices,
            created_by=created_by,
            started_at=started_at,
            updated_at=updated_at,
            registered_at=registered_at,
            first_join_at=first_join_at,
            first_uplink_at=first_uplink_at,
            seconds_to_first_uplink=seconds_to_first_uplink,
        )

        onboarding_session.additional_properties = d
        return onboarding_session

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

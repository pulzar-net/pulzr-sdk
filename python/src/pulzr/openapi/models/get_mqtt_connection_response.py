from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_mqtt_connection_response_examples import (
        GetMqttConnectionResponseExamples,
    )
    from ..models.get_mqtt_connection_response_last_attempt import (
        GetMqttConnectionResponseLastAttempt,
    )
    from ..models.get_mqtt_connection_response_scopes import (
        GetMqttConnectionResponseScopes,
    )
    from ..models.get_mqtt_connection_response_session import (
        GetMqttConnectionResponseSession,
    )
    from ..models.get_mqtt_connection_response_topics import (
        GetMqttConnectionResponseTopics,
    )


T = TypeVar("T", bound="GetMqttConnectionResponse")


@_attrs_define
class GetMqttConnectionResponse:
    """
    Attributes:
        host (str):
        port (int):
        tls (bool):
        username (str): The org alias.
        topics (GetMqttConnectionResponseTopics):
        scopes (GetMqttConnectionResponseScopes | Unset):
        qos (int | Unset):
        retained (bool | Unset):
        examples (GetMqttConnectionResponseExamples | Unset):
        connected (bool | None | Unset):
        sessions (list[GetMqttConnectionResponseSession] | Unset): Application sessions this network authenticated,
            newest first, up to 20.
        last_attempt (GetMqttConnectionResponseLastAttempt | None | Unset):
    """

    host: str
    port: int
    tls: bool
    username: str
    topics: GetMqttConnectionResponseTopics
    scopes: GetMqttConnectionResponseScopes | Unset = UNSET
    qos: int | Unset = UNSET
    retained: bool | Unset = UNSET
    examples: GetMqttConnectionResponseExamples | Unset = UNSET
    connected: bool | None | Unset = UNSET
    sessions: list[GetMqttConnectionResponseSession] | Unset = UNSET
    last_attempt: GetMqttConnectionResponseLastAttempt | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_mqtt_connection_response_last_attempt import (
            GetMqttConnectionResponseLastAttempt,  # noqa: PLC0415
        )

        host = self.host

        port = self.port

        tls = self.tls

        username = self.username

        topics = self.topics.to_dict()

        scopes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes.to_dict()

        qos = self.qos

        retained = self.retained

        examples: dict[str, Any] | Unset = UNSET
        if not isinstance(self.examples, Unset):
            examples = self.examples.to_dict()

        connected: bool | None | Unset
        if isinstance(self.connected, Unset):
            connected = UNSET
        else:
            connected = self.connected

        sessions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sessions, Unset):
            sessions = []
            for sessions_item_data in self.sessions:
                sessions_item = sessions_item_data.to_dict()
                sessions.append(sessions_item)

        last_attempt: dict[str, Any] | None | Unset
        if isinstance(self.last_attempt, Unset):
            last_attempt = UNSET
        elif isinstance(self.last_attempt, GetMqttConnectionResponseLastAttempt):
            last_attempt = self.last_attempt.to_dict()
        else:
            last_attempt = self.last_attempt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "port": port,
                "tls": tls,
                "username": username,
                "topics": topics,
            }
        )
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if qos is not UNSET:
            field_dict["qos"] = qos
        if retained is not UNSET:
            field_dict["retained"] = retained
        if examples is not UNSET:
            field_dict["examples"] = examples
        if connected is not UNSET:
            field_dict["connected"] = connected
        if sessions is not UNSET:
            field_dict["sessions"] = sessions
        if last_attempt is not UNSET:
            field_dict["lastAttempt"] = last_attempt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_mqtt_connection_response_examples import (
            GetMqttConnectionResponseExamples,  # noqa: PLC0415
        )
        from ..models.get_mqtt_connection_response_last_attempt import (
            GetMqttConnectionResponseLastAttempt,  # noqa: PLC0415
        )
        from ..models.get_mqtt_connection_response_scopes import (
            GetMqttConnectionResponseScopes,  # noqa: PLC0415
        )
        from ..models.get_mqtt_connection_response_session import (
            GetMqttConnectionResponseSession,  # noqa: PLC0415
        )
        from ..models.get_mqtt_connection_response_topics import (
            GetMqttConnectionResponseTopics,  # noqa: PLC0415
        )

        d = dict(src_dict)
        host = d.pop("host")

        port = d.pop("port")

        tls = d.pop("tls")

        username = d.pop("username")

        topics = GetMqttConnectionResponseTopics.from_dict(d.pop("topics"))

        _scopes = d.pop("scopes", UNSET)
        scopes: GetMqttConnectionResponseScopes | Unset
        if isinstance(_scopes, Unset):
            scopes = UNSET
        else:
            scopes = GetMqttConnectionResponseScopes.from_dict(_scopes)

        qos = d.pop("qos", UNSET)

        retained = d.pop("retained", UNSET)

        _examples = d.pop("examples", UNSET)
        examples: GetMqttConnectionResponseExamples | Unset
        if isinstance(_examples, Unset):
            examples = UNSET
        else:
            examples = GetMqttConnectionResponseExamples.from_dict(_examples)

        def _parse_connected(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        connected = _parse_connected(d.pop("connected", UNSET))

        _sessions = d.pop("sessions", UNSET)
        sessions: list[GetMqttConnectionResponseSession] | Unset = UNSET
        if _sessions is not UNSET:
            sessions = []
            for sessions_item_data in _sessions:
                sessions_item = GetMqttConnectionResponseSession.from_dict(
                    sessions_item_data
                )

                sessions.append(sessions_item)

        def _parse_last_attempt(
            data: object,
        ) -> GetMqttConnectionResponseLastAttempt | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_attempt_type_0 = GetMqttConnectionResponseLastAttempt.from_dict(
                    data
                )

                return last_attempt_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetMqttConnectionResponseLastAttempt | None | Unset, data)

        last_attempt = _parse_last_attempt(d.pop("lastAttempt", UNSET))

        get_mqtt_connection_response = cls(
            host=host,
            port=port,
            tls=tls,
            username=username,
            topics=topics,
            scopes=scopes,
            qos=qos,
            retained=retained,
            examples=examples,
            connected=connected,
            sessions=sessions,
            last_attempt=last_attempt,
        )

        get_mqtt_connection_response.additional_properties = d
        return get_mqtt_connection_response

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

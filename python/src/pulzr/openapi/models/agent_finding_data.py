from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_finding_data_agent import AgentFindingDataAgent
    from ..models.agent_finding_data_finding import AgentFindingDataFinding


T = TypeVar("T", bound="AgentFindingData")


@_attrs_define
class AgentFindingData:
    """
    Attributes:
        agent (AgentFindingDataAgent):
        run (None | str):
        finding (AgentFindingDataFinding):
    """

    agent: AgentFindingDataAgent
    run: None | str
    finding: AgentFindingDataFinding
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.to_dict()

        run: None | str
        run = self.run

        finding = self.finding.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent": agent,
                "run": run,
                "finding": finding,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_finding_data_agent import AgentFindingDataAgent  # noqa: PLC0415
        from ..models.agent_finding_data_finding import AgentFindingDataFinding  # noqa: PLC0415

        d = dict(src_dict)
        agent = AgentFindingDataAgent.from_dict(d.pop("agent"))

        def _parse_run(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        run = _parse_run(d.pop("run"))

        finding = AgentFindingDataFinding.from_dict(d.pop("finding"))

        agent_finding_data = cls(
            agent=agent,
            run=run,
            finding=finding,
        )

        agent_finding_data.additional_properties = d
        return agent_finding_data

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

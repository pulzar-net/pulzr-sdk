from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_usage import AiUsage
    from ..models.mapping_suggestion_proposal import MappingSuggestionProposal
    from ..models.mapping_suggestion_reasons import MappingSuggestionReasons
    from ..models.mapping_suggestion_rejected_item import MappingSuggestionRejectedItem


T = TypeVar("T", bound="MappingSuggestion")


@_attrs_define
class MappingSuggestion:
    """
    Attributes:
        device_type_id (UUID):
        proposal (MappingSuggestionProposal):
        reasons (MappingSuggestionReasons):
        rejected (list[MappingSuggestionRejectedItem]):
        notes (str):
        usage (AiUsage | None | Unset):
    """

    device_type_id: UUID
    proposal: MappingSuggestionProposal
    reasons: MappingSuggestionReasons
    rejected: list[MappingSuggestionRejectedItem]
    notes: str
    usage: AiUsage | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ai_usage import AiUsage  # noqa: PLC0415

        device_type_id = str(self.device_type_id)

        proposal = self.proposal.to_dict()

        reasons = self.reasons.to_dict()

        rejected = []
        for rejected_item_data in self.rejected:
            rejected_item = rejected_item_data.to_dict()
            rejected.append(rejected_item)

        notes = self.notes

        usage: dict[str, Any] | None | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        elif isinstance(self.usage, AiUsage):
            usage = self.usage.to_dict()
        else:
            usage = self.usage

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceTypeId": device_type_id,
                "proposal": proposal,
                "reasons": reasons,
                "rejected": rejected,
                "notes": notes,
            }
        )
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ai_usage import AiUsage  # noqa: PLC0415
        from ..models.mapping_suggestion_proposal import MappingSuggestionProposal  # noqa: PLC0415
        from ..models.mapping_suggestion_reasons import MappingSuggestionReasons  # noqa: PLC0415
        from ..models.mapping_suggestion_rejected_item import (
            MappingSuggestionRejectedItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        device_type_id = UUID(d.pop("deviceTypeId"))

        proposal = MappingSuggestionProposal.from_dict(d.pop("proposal"))

        reasons = MappingSuggestionReasons.from_dict(d.pop("reasons"))

        rejected = []
        _rejected = d.pop("rejected")
        for rejected_item_data in _rejected:
            rejected_item = MappingSuggestionRejectedItem.from_dict(rejected_item_data)

            rejected.append(rejected_item)

        notes = d.pop("notes")

        def _parse_usage(data: object) -> AiUsage | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                usage_type_0 = AiUsage.from_dict(data)

                return usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AiUsage | None | Unset, data)

        usage = _parse_usage(d.pop("usage", UNSET))

        mapping_suggestion = cls(
            device_type_id=device_type_id,
            proposal=proposal,
            reasons=reasons,
            rejected=rejected,
            notes=notes,
            usage=usage,
        )

        mapping_suggestion.additional_properties = d
        return mapping_suggestion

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.generated_query_query import GeneratedQueryQuery
    from ..models.model_usage import ModelUsage


T = TypeVar("T", bound="GeneratedQuery")


@_attrs_define
class GeneratedQuery:
    """
    Attributes:
        query (GeneratedQueryQuery):
        explanation (str):
        usage (ModelUsage | None):
    """

    query: GeneratedQueryQuery
    explanation: str
    usage: ModelUsage | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.model_usage import ModelUsage  # noqa: PLC0415

        query = self.query.to_dict()

        explanation = self.explanation

        usage: dict[str, Any] | None
        if isinstance(self.usage, ModelUsage):
            usage = self.usage.to_dict()
        else:
            usage = self.usage

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "query": query,
                "explanation": explanation,
                "usage": usage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generated_query_query import GeneratedQueryQuery  # noqa: PLC0415
        from ..models.model_usage import ModelUsage  # noqa: PLC0415

        d = dict(src_dict)
        query = GeneratedQueryQuery.from_dict(d.pop("query"))

        explanation = d.pop("explanation")

        def _parse_usage(data: object) -> ModelUsage | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                usage_type_0 = ModelUsage.from_dict(data)

                return usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelUsage | None, data)

        usage = _parse_usage(d.pop("usage"))

        generated_query = cls(
            query=query,
            explanation=explanation,
            usage=usage,
        )

        generated_query.additional_properties = d
        return generated_query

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

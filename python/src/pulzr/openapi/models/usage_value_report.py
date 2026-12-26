from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_value import UsageValue
    from ..models.usage_value_report_period import UsageValueReportPeriod
    from ..models.usage_value_report_skipped_item import UsageValueReportSkippedItem


T = TypeVar("T", bound="UsageValueReport")


@_attrs_define
class UsageValueReport:
    """
    Attributes:
        month (str):
        reference_plan (str):
        result (list[UsageValue]):
        period (UsageValueReportPeriod | Unset):
        skipped (list[UsageValueReportSkippedItem] | Unset):
    """

    month: str
    reference_plan: str
    result: list[UsageValue]
    period: UsageValueReportPeriod | Unset = UNSET
    skipped: list[UsageValueReportSkippedItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        reference_plan = self.reference_plan

        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        period: dict[str, Any] | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.to_dict()

        skipped: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = []
            for skipped_item_data in self.skipped:
                skipped_item = skipped_item_data.to_dict()
                skipped.append(skipped_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "month": month,
                "referencePlan": reference_plan,
                "result": result,
            }
        )
        if period is not UNSET:
            field_dict["period"] = period
        if skipped is not UNSET:
            field_dict["skipped"] = skipped

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_value import UsageValue  # noqa: PLC0415
        from ..models.usage_value_report_period import UsageValueReportPeriod  # noqa: PLC0415
        from ..models.usage_value_report_skipped_item import UsageValueReportSkippedItem  # noqa: PLC0415

        d = dict(src_dict)
        month = d.pop("month")

        reference_plan = d.pop("referencePlan")

        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = UsageValue.from_dict(result_item_data)

            result.append(result_item)

        _period = d.pop("period", UNSET)
        period: UsageValueReportPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = UsageValueReportPeriod.from_dict(_period)

        _skipped = d.pop("skipped", UNSET)
        skipped: list[UsageValueReportSkippedItem] | Unset = UNSET
        if _skipped is not UNSET:
            skipped = []
            for skipped_item_data in _skipped:
                skipped_item = UsageValueReportSkippedItem.from_dict(skipped_item_data)

                skipped.append(skipped_item)

        usage_value_report = cls(
            month=month,
            reference_plan=reference_plan,
            result=result,
            period=period,
            skipped=skipped,
        )

        usage_value_report.additional_properties = d
        return usage_value_report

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

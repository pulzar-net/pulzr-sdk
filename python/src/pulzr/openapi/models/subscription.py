from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.subscription_status import SubscriptionStatus, check_subscription_status

if TYPE_CHECKING:
    from ..models.plan_offering import PlanOffering


T = TypeVar("T", bound="Subscription")


@_attrs_define
class Subscription:
    """
    Attributes:
        plan (str):
        self_serve (bool):
        status (SubscriptionStatus):
        current_period_end (datetime.datetime | None):
        trial_ends_at (datetime.datetime | None):
        cancel_at (datetime.datetime | None):
        past_due_since (datetime.datetime | None):
        grace_ends_at (datetime.datetime | None):
        writes_held (bool):
        has_payment_account (bool):
        plans (list[PlanOffering]):
        contact_url (None | str):
    """

    plan: str
    self_serve: bool
    status: SubscriptionStatus
    current_period_end: datetime.datetime | None
    trial_ends_at: datetime.datetime | None
    cancel_at: datetime.datetime | None
    past_due_since: datetime.datetime | None
    grace_ends_at: datetime.datetime | None
    writes_held: bool
    has_payment_account: bool
    plans: list[PlanOffering]
    contact_url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plan = self.plan

        self_serve = self.self_serve

        status: str = self.status

        current_period_end: None | str
        if isinstance(self.current_period_end, datetime.datetime):
            current_period_end = self.current_period_end.isoformat()
        else:
            current_period_end = self.current_period_end

        trial_ends_at: None | str
        if isinstance(self.trial_ends_at, datetime.datetime):
            trial_ends_at = self.trial_ends_at.isoformat()
        else:
            trial_ends_at = self.trial_ends_at

        cancel_at: None | str
        if isinstance(self.cancel_at, datetime.datetime):
            cancel_at = self.cancel_at.isoformat()
        else:
            cancel_at = self.cancel_at

        past_due_since: None | str
        if isinstance(self.past_due_since, datetime.datetime):
            past_due_since = self.past_due_since.isoformat()
        else:
            past_due_since = self.past_due_since

        grace_ends_at: None | str
        if isinstance(self.grace_ends_at, datetime.datetime):
            grace_ends_at = self.grace_ends_at.isoformat()
        else:
            grace_ends_at = self.grace_ends_at

        writes_held = self.writes_held

        has_payment_account = self.has_payment_account

        plans = []
        for plans_item_data in self.plans:
            plans_item = plans_item_data.to_dict()
            plans.append(plans_item)

        contact_url: None | str
        contact_url = self.contact_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "plan": plan,
                "selfServe": self_serve,
                "status": status,
                "currentPeriodEnd": current_period_end,
                "trialEndsAt": trial_ends_at,
                "cancelAt": cancel_at,
                "pastDueSince": past_due_since,
                "graceEndsAt": grace_ends_at,
                "writesHeld": writes_held,
                "hasPaymentAccount": has_payment_account,
                "plans": plans,
                "contactUrl": contact_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_offering import PlanOffering  # noqa: PLC0415

        d = dict(src_dict)
        plan = d.pop("plan")

        self_serve = d.pop("selfServe")

        status = check_subscription_status(d.pop("status"))

        def _parse_current_period_end(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                current_period_end_type_0 = datetime.datetime.fromisoformat(data)

                return current_period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        current_period_end = _parse_current_period_end(d.pop("currentPeriodEnd"))

        def _parse_trial_ends_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trial_ends_at_type_0 = datetime.datetime.fromisoformat(data)

                return trial_ends_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        trial_ends_at = _parse_trial_ends_at(d.pop("trialEndsAt"))

        def _parse_cancel_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancel_at_type_0 = datetime.datetime.fromisoformat(data)

                return cancel_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        cancel_at = _parse_cancel_at(d.pop("cancelAt"))

        def _parse_past_due_since(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                past_due_since_type_0 = datetime.datetime.fromisoformat(data)

                return past_due_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        past_due_since = _parse_past_due_since(d.pop("pastDueSince"))

        def _parse_grace_ends_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                grace_ends_at_type_0 = datetime.datetime.fromisoformat(data)

                return grace_ends_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        grace_ends_at = _parse_grace_ends_at(d.pop("graceEndsAt"))

        writes_held = d.pop("writesHeld")

        has_payment_account = d.pop("hasPaymentAccount")

        plans = []
        _plans = d.pop("plans")
        for plans_item_data in _plans:
            plans_item = PlanOffering.from_dict(plans_item_data)

            plans.append(plans_item)

        def _parse_contact_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contact_url = _parse_contact_url(d.pop("contactUrl"))

        subscription = cls(
            plan=plan,
            self_serve=self_serve,
            status=status,
            current_period_end=current_period_end,
            trial_ends_at=trial_ends_at,
            cancel_at=cancel_at,
            past_due_since=past_due_since,
            grace_ends_at=grace_ends_at,
            writes_held=writes_held,
            has_payment_account=has_payment_account,
            plans=plans,
            contact_url=contact_url,
        )

        subscription.additional_properties = d
        return subscription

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

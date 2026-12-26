from typing import Literal

SubscriptionStatus = Literal[
    "active", "canceled", "none", "past_due", "trialing", "unpaid"
]

SUBSCRIPTION_STATUS_VALUES: set[SubscriptionStatus] = {
    "active",
    "canceled",
    "none",
    "past_due",
    "trialing",
    "unpaid",
}


def check_subscription_status(value: str) -> SubscriptionStatus:
    if value in SUBSCRIPTION_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUBSCRIPTION_STATUS_VALUES!r}"
    )

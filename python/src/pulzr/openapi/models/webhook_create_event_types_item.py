from typing import Literal

WebhookCreateEventTypesItem = Literal[
    "agent.action_requested",
    "agent.finding",
    "billing.vpn_data_threshold",
    "device.created",
    "device.deleted",
    "device.joined",
    "device.offline",
    "device.online",
    "firmware.deployment_finished",
    "gateway.offline",
    "gateway.online",
    "onboarding.first_uplink",
    "uplink.received",
]

WEBHOOK_CREATE_EVENT_TYPES_ITEM_VALUES: set[WebhookCreateEventTypesItem] = {
    "agent.action_requested",
    "agent.finding",
    "billing.vpn_data_threshold",
    "device.created",
    "device.deleted",
    "device.joined",
    "device.offline",
    "device.online",
    "firmware.deployment_finished",
    "gateway.offline",
    "gateway.online",
    "onboarding.first_uplink",
    "uplink.received",
}


def check_webhook_create_event_types_item(value: str) -> WebhookCreateEventTypesItem:
    if value in WEBHOOK_CREATE_EVENT_TYPES_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WEBHOOK_CREATE_EVENT_TYPES_ITEM_VALUES!r}"
    )

from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.retry_webhook_delivery_response import RetryWebhookDeliveryResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    delivery_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/webhooks/deliveries/{delivery_id}/retry".format(
            delivery_id=quote(str(delivery_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | RetryWebhookDeliveryResponse | None:
    if response.status_code == 202:
        response_202 = RetryWebhookDeliveryResponse.from_dict(response.json())

        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | RetryWebhookDeliveryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    delivery_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RetryWebhookDeliveryResponse]:
    """Retry a delivery

     Org admin. One more attempt, now, whatever the delivery's status. A delivery that used all 8
    attempts gets one more and shows `attempt` 8 again; one still on its schedule keeps the attempts it
    had left. The endpoint must be enabled (409).

    Args:
        delivery_id (UUID):  Example: 4e6a8c0e-2b4d-4f6a-8c0e-2b4d6f8a0c3e.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RetryWebhookDeliveryResponse]
    """

    kwargs = _get_kwargs(
        delivery_id=delivery_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    delivery_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | RetryWebhookDeliveryResponse | None:
    """Retry a delivery

     Org admin. One more attempt, now, whatever the delivery's status. A delivery that used all 8
    attempts gets one more and shows `attempt` 8 again; one still on its schedule keeps the attempts it
    had left. The endpoint must be enabled (409).

    Args:
        delivery_id (UUID):  Example: 4e6a8c0e-2b4d-4f6a-8c0e-2b4d6f8a0c3e.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RetryWebhookDeliveryResponse
    """

    return sync_detailed(
        delivery_id=delivery_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    delivery_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RetryWebhookDeliveryResponse]:
    """Retry a delivery

     Org admin. One more attempt, now, whatever the delivery's status. A delivery that used all 8
    attempts gets one more and shows `attempt` 8 again; one still on its schedule keeps the attempts it
    had left. The endpoint must be enabled (409).

    Args:
        delivery_id (UUID):  Example: 4e6a8c0e-2b4d-4f6a-8c0e-2b4d6f8a0c3e.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RetryWebhookDeliveryResponse]
    """

    kwargs = _get_kwargs(
        delivery_id=delivery_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    delivery_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | RetryWebhookDeliveryResponse | None:
    """Retry a delivery

     Org admin. One more attempt, now, whatever the delivery's status. A delivery that used all 8
    attempts gets one more and shows `attempt` 8 again; one still on its schedule keeps the attempts it
    had left. The endpoint must be enabled (409).

    Args:
        delivery_id (UUID):  Example: 4e6a8c0e-2b4d-4f6a-8c0e-2b4d6f8a0c3e.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RetryWebhookDeliveryResponse
    """

    return (
        await asyncio_detailed(
            delivery_id=delivery_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

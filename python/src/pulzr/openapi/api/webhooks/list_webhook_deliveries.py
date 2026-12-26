from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_webhook_deliveries_response import ListWebhookDeliveriesResponse
from ...models.list_webhook_deliveries_status import (
    ListWebhookDeliveriesStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    webhook_id: UUID,
    *,
    status: ListWebhookDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/webhooks/{webhook_id}/deliveries".format(
            webhook_id=quote(str(webhook_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListWebhookDeliveriesResponse | None:
    if response.status_code == 200:
        response_200 = ListWebhookDeliveriesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListWebhookDeliveriesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: ListWebhookDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListWebhookDeliveriesResponse]:
    """Deliveries to an endpoint

     Newest first, with the request sent and the response received. Up to 8 attempts each, then
    `abandoned`.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        status (ListWebhookDeliveriesStatus | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListWebhookDeliveriesResponse]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
        status=status,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: ListWebhookDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Error | ListWebhookDeliveriesResponse | None:
    """Deliveries to an endpoint

     Newest first, with the request sent and the response received. Up to 8 attempts each, then
    `abandoned`.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        status (ListWebhookDeliveriesStatus | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListWebhookDeliveriesResponse
    """

    return sync_detailed(
        webhook_id=webhook_id,
        client=client,
        status=status,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: ListWebhookDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListWebhookDeliveriesResponse]:
    """Deliveries to an endpoint

     Newest first, with the request sent and the response received. Up to 8 attempts each, then
    `abandoned`.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        status (ListWebhookDeliveriesStatus | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListWebhookDeliveriesResponse]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
        status=status,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: ListWebhookDeliveriesStatus | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Error | ListWebhookDeliveriesResponse | None:
    """Deliveries to an endpoint

     Newest first, with the request sent and the response received. Up to 8 attempts each, then
    `abandoned`.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        status (ListWebhookDeliveriesStatus | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListWebhookDeliveriesResponse
    """

    return (
        await asyncio_detailed(
            webhook_id=webhook_id,
            client=client,
            status=status,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed

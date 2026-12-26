from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.send_webhook_test_response import SendWebhookTestResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    webhook_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/webhooks/{webhook_id}/test".format(
            webhook_id=quote(str(webhook_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SendWebhookTestResponse | None:
    if response.status_code == 202:
        response_202 = SendWebhookTestResponse.from_dict(response.json())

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
) -> Response[Error | SendWebhookTestResponse]:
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
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SendWebhookTestResponse]:
    """Send a test delivery

     Org admin. Queues a `webhook.test` event for this endpoint alone, sent within a second or two by the
    same path real events take: signature, retries and all. Not written to the event log.
    `data` is `{webhook: {id, url}}`. The endpoint must be enabled (409).

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendWebhookTestResponse]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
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
    x_active_org: str | Unset = UNSET,
) -> Error | SendWebhookTestResponse | None:
    """Send a test delivery

     Org admin. Queues a `webhook.test` event for this endpoint alone, sent within a second or two by the
    same path real events take: signature, retries and all. Not written to the event log.
    `data` is `{webhook: {id, url}}`. The endpoint must be enabled (409).

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendWebhookTestResponse
    """

    return sync_detailed(
        webhook_id=webhook_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SendWebhookTestResponse]:
    """Send a test delivery

     Org admin. Queues a `webhook.test` event for this endpoint alone, sent within a second or two by the
    same path real events take: signature, retries and all. Not written to the event log.
    `data` is `{webhook: {id, url}}`. The endpoint must be enabled (409).

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendWebhookTestResponse]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | SendWebhookTestResponse | None:
    """Send a test delivery

     Org admin. Queues a `webhook.test` event for this endpoint alone, sent within a second or two by the
    same path real events take: signature, retries and all. Not written to the event log.
    `data` is `{webhook: {id, url}}`. The endpoint must be enabled (409).

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendWebhookTestResponse
    """

    return (
        await asyncio_detailed(
            webhook_id=webhook_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

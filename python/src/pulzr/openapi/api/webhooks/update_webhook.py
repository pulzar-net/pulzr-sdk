from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_endpoint import WebhookEndpoint
from ...models.webhook_update import WebhookUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    webhook_id: UUID,
    *,
    body: WebhookUpdate,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/webhooks/{webhook_id}".format(
            webhook_id=quote(str(webhook_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | WebhookEndpoint | None:
    if response.status_code == 200:
        response_200 = WebhookEndpoint.from_dict(response.json())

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
) -> Response[Error | WebhookEndpoint]:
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
    body: WebhookUpdate,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | WebhookEndpoint]:
    """Change a webhook endpoint

     Org admin. Send any of the fields. Enabling clears the failure count. Disabling abandons every
    delivery
    still pending or retrying for this endpoint.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.
        body (WebhookUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookEndpoint]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
        body=body,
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
    body: WebhookUpdate,
    x_active_org: str | Unset = UNSET,
) -> Error | WebhookEndpoint | None:
    """Change a webhook endpoint

     Org admin. Send any of the fields. Enabling clears the failure count. Disabling abandons every
    delivery
    still pending or retrying for this endpoint.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.
        body (WebhookUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookEndpoint
    """

    return sync_detailed(
        webhook_id=webhook_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookUpdate,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | WebhookEndpoint]:
    """Change a webhook endpoint

     Org admin. Send any of the fields. Enabling clears the failure count. Disabling abandons every
    delivery
    still pending or retrying for this endpoint.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.
        body (WebhookUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookEndpoint]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookUpdate,
    x_active_org: str | Unset = UNSET,
) -> Error | WebhookEndpoint | None:
    """Change a webhook endpoint

     Org admin. Send any of the fields. Enabling clears the failure count. Disabling abandons every
    delivery
    still pending or retrying for this endpoint.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.
        body (WebhookUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookEndpoint
    """

    return (
        await asyncio_detailed(
            webhook_id=webhook_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

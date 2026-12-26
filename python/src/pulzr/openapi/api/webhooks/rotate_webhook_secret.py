from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_secret import WebhookSecret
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
        "url": "/api/v1/webhooks/{webhook_id}/rotate-secret".format(
            webhook_id=quote(str(webhook_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | WebhookSecret | None:
    if response.status_code == 200:
        response_200 = WebhookSecret.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | WebhookSecret]:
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
) -> Response[Error | WebhookSecret]:
    """Rotate the signing secret

     Org admin. Returns the new secret, shown this once. For 24 hours deliveries carry two `v1=`
    signatures,
    one per secret, so a receiver can be redeployed without refusing any. A second rotation inside the
    24 hours drops the oldest secret.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookSecret]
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
) -> Error | WebhookSecret | None:
    """Rotate the signing secret

     Org admin. Returns the new secret, shown this once. For 24 hours deliveries carry two `v1=`
    signatures,
    one per secret, so a receiver can be redeployed without refusing any. A second rotation inside the
    24 hours drops the oldest secret.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookSecret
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
) -> Response[Error | WebhookSecret]:
    """Rotate the signing secret

     Org admin. Returns the new secret, shown this once. For 24 hours deliveries carry two `v1=`
    signatures,
    one per secret, so a receiver can be redeployed without refusing any. A second rotation inside the
    24 hours drops the oldest secret.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookSecret]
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
) -> Error | WebhookSecret | None:
    """Rotate the signing secret

     Org admin. Returns the new secret, shown this once. For 24 hours deliveries carry two `v1=`
    signatures,
    one per secret, so a receiver can be redeployed without refusing any. A second rotation inside the
    24 hours drops the oldest secret.

    Args:
        webhook_id (UUID):  Example: 0b9e7c52-3d1a-4f8e-a6c4-2e5d7f9b1a30.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookSecret
    """

    return (
        await asyncio_detailed(
            webhook_id=webhook_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

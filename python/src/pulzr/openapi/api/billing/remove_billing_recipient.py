from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.billing_recipients import BillingRecipients
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    recipient_id: int,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/billing/recipients/{recipient_id}".format(
            recipient_id=quote(str(recipient_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BillingRecipients | Error | None:
    if response.status_code == 200:
        response_200 = BillingRecipients.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BillingRecipients | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    recipient_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[BillingRecipients | Error]:
    """Remove a billing email

     Org admin, signed in; an API key is refused.

    Args:
        recipient_id (int):  Example: 1.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingRecipients | Error]
    """

    kwargs = _get_kwargs(
        recipient_id=recipient_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recipient_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> BillingRecipients | Error | None:
    """Remove a billing email

     Org admin, signed in; an API key is refused.

    Args:
        recipient_id (int):  Example: 1.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingRecipients | Error
    """

    return sync_detailed(
        recipient_id=recipient_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    recipient_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[BillingRecipients | Error]:
    """Remove a billing email

     Org admin, signed in; an API key is refused.

    Args:
        recipient_id (int):  Example: 1.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingRecipients | Error]
    """

    kwargs = _get_kwargs(
        recipient_id=recipient_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recipient_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> BillingRecipients | Error | None:
    """Remove a billing email

     Org admin, signed in; an API key is refused.

    Args:
        recipient_id (int):  Example: 1.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingRecipients | Error
    """

    return (
        await asyncio_detailed(
            recipient_id=recipient_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

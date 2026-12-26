from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.withdraw_registry_entry_request import WithdrawRegistryEntryRequest
from ...models.withdrawn_entry import WithdrawnEntry
from ...types import UNSET, Response, Unset


def _get_kwargs(
    entry_id: UUID,
    *,
    body: WithdrawRegistryEntryRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/device-registry/{entry_id}".format(
            entry_id=quote(str(entry_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | WithdrawnEntry | None:
    if response.status_code == 200:
        response_200 = WithdrawnEntry.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | QuotaError | WithdrawnEntry]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    entry_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WithdrawRegistryEntryRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | WithdrawnEntry]:
    """Withdraw an unclaimed device from the registry

     Org admin. `confirm` is the DevEUI. The sealed key is wiped.

    Args:
        entry_id (UUID):  Example: 6a1f0c3e-2b4d-4e5f-8a9b-0c1d2e3f4a5b.
        x_active_org (str | Unset):  Example: usc.
        body (WithdrawRegistryEntryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | WithdrawnEntry]
    """

    kwargs = _get_kwargs(
        entry_id=entry_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    entry_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WithdrawRegistryEntryRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | WithdrawnEntry | None:
    """Withdraw an unclaimed device from the registry

     Org admin. `confirm` is the DevEUI. The sealed key is wiped.

    Args:
        entry_id (UUID):  Example: 6a1f0c3e-2b4d-4e5f-8a9b-0c1d2e3f4a5b.
        x_active_org (str | Unset):  Example: usc.
        body (WithdrawRegistryEntryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | WithdrawnEntry
    """

    return sync_detailed(
        entry_id=entry_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    entry_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WithdrawRegistryEntryRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | WithdrawnEntry]:
    """Withdraw an unclaimed device from the registry

     Org admin. `confirm` is the DevEUI. The sealed key is wiped.

    Args:
        entry_id (UUID):  Example: 6a1f0c3e-2b4d-4e5f-8a9b-0c1d2e3f4a5b.
        x_active_org (str | Unset):  Example: usc.
        body (WithdrawRegistryEntryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | WithdrawnEntry]
    """

    kwargs = _get_kwargs(
        entry_id=entry_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    entry_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WithdrawRegistryEntryRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | WithdrawnEntry | None:
    """Withdraw an unclaimed device from the registry

     Org admin. `confirm` is the DevEUI. The sealed key is wiped.

    Args:
        entry_id (UUID):  Example: 6a1f0c3e-2b4d-4e5f-8a9b-0c1d2e3f4a5b.
        x_active_org (str | Unset):  Example: usc.
        body (WithdrawRegistryEntryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | WithdrawnEntry
    """

    return (
        await asyncio_detailed(
            entry_id=entry_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

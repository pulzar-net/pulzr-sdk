from http import HTTPStatus
from typing import Any, Literal

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_audit_entries_response import ListAuditEntriesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 100,
    action: str | Unset = UNSET,
    user: str | Unset = UNSET,
    all_orgs: Literal["true"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["action"] = action

    params["user"] = user

    params["allOrgs"] = all_orgs

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/audit",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListAuditEntriesResponse | None:
    if response.status_code == 200:
        response_200 = ListAuditEntriesResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListAuditEntriesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    action: str | Unset = UNSET,
    user: str | Unset = UNSET,
    all_orgs: Literal["true"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListAuditEntriesResponse]:
    """Audit log

     Org admin (a key needs `org:admin`). Newest first. Every mutation is
    recorded, including calls through `/api/chirpstack`, and reading a
    device password or opening a frame stream. Changes Pulzr staff make to
    the org's gateways, SIMs and devices are here too, marked `byStaff`.

    Args:
        limit (int | Unset):  Default: 100.
        action (str | Unset):
        user (str | Unset):
        all_orgs (Literal['true'] | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAuditEntriesResponse]
    """

    kwargs = _get_kwargs(
        limit=limit,
        action=action,
        user=user,
        all_orgs=all_orgs,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    action: str | Unset = UNSET,
    user: str | Unset = UNSET,
    all_orgs: Literal["true"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListAuditEntriesResponse | None:
    """Audit log

     Org admin (a key needs `org:admin`). Newest first. Every mutation is
    recorded, including calls through `/api/chirpstack`, and reading a
    device password or opening a frame stream. Changes Pulzr staff make to
    the org's gateways, SIMs and devices are here too, marked `byStaff`.

    Args:
        limit (int | Unset):  Default: 100.
        action (str | Unset):
        user (str | Unset):
        all_orgs (Literal['true'] | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAuditEntriesResponse
    """

    return sync_detailed(
        client=client,
        limit=limit,
        action=action,
        user=user,
        all_orgs=all_orgs,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    action: str | Unset = UNSET,
    user: str | Unset = UNSET,
    all_orgs: Literal["true"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListAuditEntriesResponse]:
    """Audit log

     Org admin (a key needs `org:admin`). Newest first. Every mutation is
    recorded, including calls through `/api/chirpstack`, and reading a
    device password or opening a frame stream. Changes Pulzr staff make to
    the org's gateways, SIMs and devices are here too, marked `byStaff`.

    Args:
        limit (int | Unset):  Default: 100.
        action (str | Unset):
        user (str | Unset):
        all_orgs (Literal['true'] | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAuditEntriesResponse]
    """

    kwargs = _get_kwargs(
        limit=limit,
        action=action,
        user=user,
        all_orgs=all_orgs,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    action: str | Unset = UNSET,
    user: str | Unset = UNSET,
    all_orgs: Literal["true"] | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListAuditEntriesResponse | None:
    """Audit log

     Org admin (a key needs `org:admin`). Newest first. Every mutation is
    recorded, including calls through `/api/chirpstack`, and reading a
    device password or opening a frame stream. Changes Pulzr staff make to
    the org's gateways, SIMs and devices are here too, marked `byStaff`.

    Args:
        limit (int | Unset):  Default: 100.
        action (str | Unset):
        user (str | Unset):
        all_orgs (Literal['true'] | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAuditEntriesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            action=action,
            user=user,
            all_orgs=all_orgs,
            x_active_org=x_active_org,
        )
    ).parsed

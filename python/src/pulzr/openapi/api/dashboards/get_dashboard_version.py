from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dashboard_revision import DashboardRevision
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dashboard_id: UUID,
    oid: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/dashboards/{dashboard_id}/versions/{oid}".format(
            dashboard_id=quote(str(dashboard_id), safe=""),
            oid=quote(str(oid), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DashboardRevision | Error | None:
    if response.status_code == 200:
        response_200 = DashboardRevision.from_dict(response.json())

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
) -> Response[DashboardRevision | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dashboard_id: UUID,
    oid: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[DashboardRevision | Error]:
    """One dashboard revision

    Args:
        dashboard_id (UUID):  Example: 2f4a6c8e-0b1d-4f3a-8c5e-7a9b1d3f5c6e.
        oid (str):  Example: HEAD.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DashboardRevision | Error]
    """

    kwargs = _get_kwargs(
        dashboard_id=dashboard_id,
        oid=oid,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dashboard_id: UUID,
    oid: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> DashboardRevision | Error | None:
    """One dashboard revision

    Args:
        dashboard_id (UUID):  Example: 2f4a6c8e-0b1d-4f3a-8c5e-7a9b1d3f5c6e.
        oid (str):  Example: HEAD.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DashboardRevision | Error
    """

    return sync_detailed(
        dashboard_id=dashboard_id,
        oid=oid,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dashboard_id: UUID,
    oid: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[DashboardRevision | Error]:
    """One dashboard revision

    Args:
        dashboard_id (UUID):  Example: 2f4a6c8e-0b1d-4f3a-8c5e-7a9b1d3f5c6e.
        oid (str):  Example: HEAD.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DashboardRevision | Error]
    """

    kwargs = _get_kwargs(
        dashboard_id=dashboard_id,
        oid=oid,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dashboard_id: UUID,
    oid: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> DashboardRevision | Error | None:
    """One dashboard revision

    Args:
        dashboard_id (UUID):  Example: 2f4a6c8e-0b1d-4f3a-8c5e-7a9b1d3f5c6e.
        oid (str):  Example: HEAD.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DashboardRevision | Error
    """

    return (
        await asyncio_detailed(
            dashboard_id=dashboard_id,
            oid=oid,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

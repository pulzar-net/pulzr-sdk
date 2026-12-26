from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_application_roles_response import ListApplicationRolesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    application_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/applications/{application_id}/members".format(
            application_id=quote(str(application_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListApplicationRolesResponse | None:
    if response.status_code == 200:
        response_200 = ListApplicationRolesResponse.from_dict(response.json())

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
) -> Response[Error | ListApplicationRolesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListApplicationRolesResponse]:
    """Who holds a role in an application

     Anyone with a role in the application, or an org admin. Not available to API keys. `members` lists
    who a role can be given to, for an owner or an org admin; null for others.

    Args:
        application_id (UUID):  Example: 1f0c6b7e-5d1a-4c2b-9e3f-7a8b9c0d1e2f.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListApplicationRolesResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListApplicationRolesResponse | None:
    """Who holds a role in an application

     Anyone with a role in the application, or an org admin. Not available to API keys. `members` lists
    who a role can be given to, for an owner or an org admin; null for others.

    Args:
        application_id (UUID):  Example: 1f0c6b7e-5d1a-4c2b-9e3f-7a8b9c0d1e2f.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListApplicationRolesResponse
    """

    return sync_detailed(
        application_id=application_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListApplicationRolesResponse]:
    """Who holds a role in an application

     Anyone with a role in the application, or an org admin. Not available to API keys. `members` lists
    who a role can be given to, for an owner or an org admin; null for others.

    Args:
        application_id (UUID):  Example: 1f0c6b7e-5d1a-4c2b-9e3f-7a8b9c0d1e2f.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListApplicationRolesResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListApplicationRolesResponse | None:
    """Who holds a role in an application

     Anyone with a role in the application, or an org admin. Not available to API keys. `members` lists
    who a role can be given to, for an owner or an org admin; null for others.

    Args:
        application_id (UUID):  Example: 1f0c6b7e-5d1a-4c2b-9e3f-7a8b9c0d1e2f.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListApplicationRolesResponse
    """

    return (
        await asyncio_detailed(
            application_id=application_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.org_access import OrgAccess
from ...types import Response


def _get_kwargs(
    alias: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/access/{alias}".format(
            alias=quote(str(alias), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | OrgAccess | None:
    if response.status_code == 200:
        response_200 = OrgAccess.from_dict(response.json())

        return response_200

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
) -> Response[Error | OrgAccess]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alias: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | OrgAccess]:
    """Who can reach an organization, and how

     Pulzr staff, or the admins of the partner above it signed in through its admin client. Its own `net`
    members, the people of the organizations that manage it, the partner's admins, and the partner's
    people with their grants: whether they have signed in, and whether their latest sign-in still named
    the partner organization the org map needs. Read where each lives: `net` members from its sign-in
    service, partner people from Pulzr's grants.

    Args:
        alias (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OrgAccess]
    """

    kwargs = _get_kwargs(
        alias=alias,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alias: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | OrgAccess | None:
    """Who can reach an organization, and how

     Pulzr staff, or the admins of the partner above it signed in through its admin client. Its own `net`
    members, the people of the organizations that manage it, the partner's admins, and the partner's
    people with their grants: whether they have signed in, and whether their latest sign-in still named
    the partner organization the org map needs. Read where each lives: `net` members from its sign-in
    service, partner people from Pulzr's grants.

    Args:
        alias (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OrgAccess
    """

    return sync_detailed(
        alias=alias,
        client=client,
    ).parsed


async def asyncio_detailed(
    alias: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | OrgAccess]:
    """Who can reach an organization, and how

     Pulzr staff, or the admins of the partner above it signed in through its admin client. Its own `net`
    members, the people of the organizations that manage it, the partner's admins, and the partner's
    people with their grants: whether they have signed in, and whether their latest sign-in still named
    the partner organization the org map needs. Read where each lives: `net` members from its sign-in
    service, partner people from Pulzr's grants.

    Args:
        alias (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OrgAccess]
    """

    kwargs = _get_kwargs(
        alias=alias,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alias: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | OrgAccess | None:
    """Who can reach an organization, and how

     Pulzr staff, or the admins of the partner above it signed in through its admin client. Its own `net`
    members, the people of the organizations that manage it, the partner's admins, and the partner's
    people with their grants: whether they have signed in, and whether their latest sign-in still named
    the partner organization the org map needs. Read where each lives: `net` members from its sign-in
    service, partner people from Pulzr's grants.

    Args:
        alias (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OrgAccess
    """

    return (
        await asyncio_detailed(
            alias=alias,
            client=client,
        )
    ).parsed

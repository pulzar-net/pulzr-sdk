from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alias_check import AliasCheck
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    alias: str,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["alias"] = alias

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/signup/alias",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AliasCheck | Error | None:
    if response.status_code == 200:
        response_200 = AliasCheck.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AliasCheck | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    alias: str,
    x_active_org: str | Unset = UNSET,
) -> Response[AliasCheck | Error]:
    """Is an alias free

     A signed-in person, no organization needed. Not available to API keys. 30 lookups a minute per
    person.

    Args:
        alias (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AliasCheck | Error]
    """

    kwargs = _get_kwargs(
        alias=alias,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    alias: str,
    x_active_org: str | Unset = UNSET,
) -> AliasCheck | Error | None:
    """Is an alias free

     A signed-in person, no organization needed. Not available to API keys. 30 lookups a minute per
    person.

    Args:
        alias (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AliasCheck | Error
    """

    return sync_detailed(
        client=client,
        alias=alias,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    alias: str,
    x_active_org: str | Unset = UNSET,
) -> Response[AliasCheck | Error]:
    """Is an alias free

     A signed-in person, no organization needed. Not available to API keys. 30 lookups a minute per
    person.

    Args:
        alias (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AliasCheck | Error]
    """

    kwargs = _get_kwargs(
        alias=alias,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    alias: str,
    x_active_org: str | Unset = UNSET,
) -> AliasCheck | Error | None:
    """Is an alias free

     A signed-in person, no organization needed. Not available to API keys. 30 lookups a minute per
    person.

    Args:
        alias (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AliasCheck | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            alias=alias,
            x_active_org=x_active_org,
        )
    ).parsed

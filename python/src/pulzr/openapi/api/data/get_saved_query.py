from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.saved_query_detail import SavedQueryDetail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    query_id: UUID,
    *,
    at: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["at"] = at

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/queries/{query_id}".format(
            query_id=quote(str(query_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SavedQueryDetail | None:
    if response.status_code == 200:
        response_200 = SavedQueryDetail.from_dict(response.json())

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
) -> Response[Error | SavedQueryDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    query_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    at: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SavedQueryDetail]:
    """A saved query

     The newest revision, or the one named by `at`. `query` is null and `commit` absent when nothing was
    ever committed.

    Args:
        query_id (UUID):  Example: 2b3c4d5e-6f70-4812-9a3b-4c5d6e7f8091.
        at (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SavedQueryDetail]
    """

    kwargs = _get_kwargs(
        query_id=query_id,
        at=at,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    query_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    at: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | SavedQueryDetail | None:
    """A saved query

     The newest revision, or the one named by `at`. `query` is null and `commit` absent when nothing was
    ever committed.

    Args:
        query_id (UUID):  Example: 2b3c4d5e-6f70-4812-9a3b-4c5d6e7f8091.
        at (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SavedQueryDetail
    """

    return sync_detailed(
        query_id=query_id,
        client=client,
        at=at,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    query_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    at: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SavedQueryDetail]:
    """A saved query

     The newest revision, or the one named by `at`. `query` is null and `commit` absent when nothing was
    ever committed.

    Args:
        query_id (UUID):  Example: 2b3c4d5e-6f70-4812-9a3b-4c5d6e7f8091.
        at (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SavedQueryDetail]
    """

    kwargs = _get_kwargs(
        query_id=query_id,
        at=at,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    query_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    at: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | SavedQueryDetail | None:
    """A saved query

     The newest revision, or the one named by `at`. `query` is null and `commit` absent when nothing was
    ever committed.

    Args:
        query_id (UUID):  Example: 2b3c4d5e-6f70-4812-9a3b-4c5d6e7f8091.
        at (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SavedQueryDetail
    """

    return (
        await asyncio_detailed(
            query_id=query_id,
            client=client,
            at=at,
            x_active_org=x_active_org,
        )
    ).parsed

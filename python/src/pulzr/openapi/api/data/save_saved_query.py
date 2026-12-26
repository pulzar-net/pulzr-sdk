from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.save_saved_query_response import SaveSavedQueryResponse
from ...models.saved_query_revision import SavedQueryRevision
from ...types import UNSET, Response, Unset


def _get_kwargs(
    query_id: UUID,
    *,
    body: SavedQueryRevision,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/queries/{query_id}".format(
            query_id=quote(str(query_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SaveSavedQueryResponse | None:
    if response.status_code == 200:
        response_200 = SaveSavedQueryResponse.from_dict(response.json())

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
) -> Response[Error | SaveSavedQueryResponse]:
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
    body: SavedQueryRevision,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SaveSavedQueryResponse]:
    """Save a new revision

     Always a new revision; nothing is overwritten. `description` is kept when left out. At most 64 KiB
    for query and text together.

    Args:
        query_id (UUID):  Example: 2b3c4d5e-6f70-4812-9a3b-4c5d6e7f8091.
        x_active_org (str | Unset):  Example: usc.
        body (SavedQueryRevision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SaveSavedQueryResponse]
    """

    kwargs = _get_kwargs(
        query_id=query_id,
        body=body,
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
    body: SavedQueryRevision,
    x_active_org: str | Unset = UNSET,
) -> Error | SaveSavedQueryResponse | None:
    """Save a new revision

     Always a new revision; nothing is overwritten. `description` is kept when left out. At most 64 KiB
    for query and text together.

    Args:
        query_id (UUID):  Example: 2b3c4d5e-6f70-4812-9a3b-4c5d6e7f8091.
        x_active_org (str | Unset):  Example: usc.
        body (SavedQueryRevision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SaveSavedQueryResponse
    """

    return sync_detailed(
        query_id=query_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    query_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SavedQueryRevision,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SaveSavedQueryResponse]:
    """Save a new revision

     Always a new revision; nothing is overwritten. `description` is kept when left out. At most 64 KiB
    for query and text together.

    Args:
        query_id (UUID):  Example: 2b3c4d5e-6f70-4812-9a3b-4c5d6e7f8091.
        x_active_org (str | Unset):  Example: usc.
        body (SavedQueryRevision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SaveSavedQueryResponse]
    """

    kwargs = _get_kwargs(
        query_id=query_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    query_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SavedQueryRevision,
    x_active_org: str | Unset = UNSET,
) -> Error | SaveSavedQueryResponse | None:
    """Save a new revision

     Always a new revision; nothing is overwritten. `description` is kept when left out. At most 64 KiB
    for query and text together.

    Args:
        query_id (UUID):  Example: 2b3c4d5e-6f70-4812-9a3b-4c5d6e7f8091.
        x_active_org (str | Unset):  Example: usc.
        body (SavedQueryRevision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SaveSavedQueryResponse
    """

    return (
        await asyncio_detailed(
            query_id=query_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

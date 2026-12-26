from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_mapper_fixes_request import AddMapperFixesRequest
from ...models.error import Error
from ...models.mapper_session import MapperSession
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: UUID,
    *,
    body: AddMapperFixesRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/coverage/sessions/{session_id}/fixes".format(
            session_id=quote(str(session_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MapperSession | QuotaError | None:
    if response.status_code == 200:
        response_200 = MapperSession.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MapperSession | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AddMapperFixesRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | MapperSession | QuotaError]:
    """Where the phone is

     Only the person who started the session may add to it. A batch whose newest fix is more than 30
    seconds from the server's clock is moved onto it. Fixes less precise than 100 m are kept and not
    matched.

    Args:
        session_id (UUID):  Example: 3f1c2b4a-5d6e-4f70-8a9b-0c1d2e3f4a5b.
        x_active_org (str | Unset):  Example: usc.
        body (AddMapperFixesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MapperSession | QuotaError]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AddMapperFixesRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | MapperSession | QuotaError | None:
    """Where the phone is

     Only the person who started the session may add to it. A batch whose newest fix is more than 30
    seconds from the server's clock is moved onto it. Fixes less precise than 100 m are kept and not
    matched.

    Args:
        session_id (UUID):  Example: 3f1c2b4a-5d6e-4f70-8a9b-0c1d2e3f4a5b.
        x_active_org (str | Unset):  Example: usc.
        body (AddMapperFixesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MapperSession | QuotaError
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AddMapperFixesRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | MapperSession | QuotaError]:
    """Where the phone is

     Only the person who started the session may add to it. A batch whose newest fix is more than 30
    seconds from the server's clock is moved onto it. Fixes less precise than 100 m are kept and not
    matched.

    Args:
        session_id (UUID):  Example: 3f1c2b4a-5d6e-4f70-8a9b-0c1d2e3f4a5b.
        x_active_org (str | Unset):  Example: usc.
        body (AddMapperFixesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MapperSession | QuotaError]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AddMapperFixesRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | MapperSession | QuotaError | None:
    """Where the phone is

     Only the person who started the session may add to it. A batch whose newest fix is more than 30
    seconds from the server's clock is moved onto it. Fixes less precise than 100 m are kept and not
    matched.

    Args:
        session_id (UUID):  Example: 3f1c2b4a-5d6e-4f70-8a9b-0c1d2e3f4a5b.
        x_active_org (str | Unset):  Example: usc.
        body (AddMapperFixesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MapperSession | QuotaError
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

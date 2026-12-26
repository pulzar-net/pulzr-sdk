from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.remove_member_request import RemoveMemberRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    member_id: UUID,
    *,
    body: RemoveMemberRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/members/{member_id}".format(
            member_id=quote(str(member_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RemoveMemberRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Remove a member

     Org admin. Not available to API keys. Confirm by sending the member's email as `confirm` in the
    body.
    Their account stays; their access and their API keys stop. The last admin cannot be removed.

    Args:
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (RemoveMemberRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        member_id=member_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RemoveMemberRequest,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | None:
    """Remove a member

     Org admin. Not available to API keys. Confirm by sending the member's email as `confirm` in the
    body.
    Their account stays; their access and their API keys stop. The last admin cannot be removed.

    Args:
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (RemoveMemberRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        member_id=member_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RemoveMemberRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Remove a member

     Org admin. Not available to API keys. Confirm by sending the member's email as `confirm` in the
    body.
    Their account stays; their access and their API keys stop. The last admin cannot be removed.

    Args:
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (RemoveMemberRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        member_id=member_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RemoveMemberRequest,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | None:
    """Remove a member

     Org admin. Not available to API keys. Confirm by sending the member's email as `confirm` in the
    body.
    Their account stays; their access and their API keys stop. The last admin cannot be removed.

    Args:
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (RemoveMemberRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            member_id=member_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

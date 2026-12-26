from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.set_member_role_request import SetMemberRoleRequest
from ...models.set_member_role_response import SetMemberRoleResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    member_id: UUID,
    *,
    body: SetMemberRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/members/{member_id}/role".format(
            member_id=quote(str(member_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SetMemberRoleResponse | None:
    if response.status_code == 200:
        response_200 = SetMemberRoleResponse.from_dict(response.json())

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
) -> Response[Error | SetMemberRoleResponse]:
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
    body: SetMemberRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SetMemberRoleResponse]:
    """Make a member admin, or not

     Org admin. Not available to API keys. The last admin cannot be demoted (409). `changed` is false
    when the role was already this.

    Args:
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (SetMemberRoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetMemberRoleResponse]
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
    body: SetMemberRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | SetMemberRoleResponse | None:
    """Make a member admin, or not

     Org admin. Not available to API keys. The last admin cannot be demoted (409). `changed` is false
    when the role was already this.

    Args:
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (SetMemberRoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetMemberRoleResponse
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
    body: SetMemberRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SetMemberRoleResponse]:
    """Make a member admin, or not

     Org admin. Not available to API keys. The last admin cannot be demoted (409). `changed` is false
    when the role was already this.

    Args:
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (SetMemberRoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetMemberRoleResponse]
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
    body: SetMemberRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | SetMemberRoleResponse | None:
    """Make a member admin, or not

     Org admin. Not available to API keys. The last admin cannot be demoted (409). `changed` is false
    when the role was already this.

    Args:
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (SetMemberRoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetMemberRoleResponse
    """

    return (
        await asyncio_detailed(
            member_id=member_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

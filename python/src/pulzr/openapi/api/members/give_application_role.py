from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.give_application_role_request import GiveApplicationRoleRequest
from ...models.give_application_role_response import GiveApplicationRoleResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    application_id: UUID,
    member_id: UUID,
    *,
    body: GiveApplicationRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/applications/{application_id}/members/{member_id}".format(
            application_id=quote(str(application_id), safe=""),
            member_id=quote(str(member_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GiveApplicationRoleResponse | None:
    if response.status_code == 200:
        response_200 = GiveApplicationRoleResponse.from_dict(response.json())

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
) -> Response[Error | GiveApplicationRoleResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: UUID,
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: GiveApplicationRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GiveApplicationRoleResponse]:
    """Give a member a role in an application

     The application's owner, or an org admin. Not available to API keys. Replaces any role they held in
    it.

    Args:
        application_id (UUID):  Example: 1f0c6b7e-5d1a-4c2b-9e3f-7a8b9c0d1e2f.
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (GiveApplicationRoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GiveApplicationRoleResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        member_id=member_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application_id: UUID,
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: GiveApplicationRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GiveApplicationRoleResponse | None:
    """Give a member a role in an application

     The application's owner, or an org admin. Not available to API keys. Replaces any role they held in
    it.

    Args:
        application_id (UUID):  Example: 1f0c6b7e-5d1a-4c2b-9e3f-7a8b9c0d1e2f.
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (GiveApplicationRoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GiveApplicationRoleResponse
    """

    return sync_detailed(
        application_id=application_id,
        member_id=member_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    application_id: UUID,
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: GiveApplicationRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GiveApplicationRoleResponse]:
    """Give a member a role in an application

     The application's owner, or an org admin. Not available to API keys. Replaces any role they held in
    it.

    Args:
        application_id (UUID):  Example: 1f0c6b7e-5d1a-4c2b-9e3f-7a8b9c0d1e2f.
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (GiveApplicationRoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GiveApplicationRoleResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        member_id=member_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application_id: UUID,
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: GiveApplicationRoleRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GiveApplicationRoleResponse | None:
    """Give a member a role in an application

     The application's owner, or an org admin. Not available to API keys. Replaces any role they held in
    it.

    Args:
        application_id (UUID):  Example: 1f0c6b7e-5d1a-4c2b-9e3f-7a8b9c0d1e2f.
        member_id (UUID):  Example: 7c6b5a49-3827-4615-a4f3-e2d1c0b9a8f7.
        x_active_org (str | Unset):  Example: usc.
        body (GiveApplicationRoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GiveApplicationRoleResponse
    """

    return (
        await asyncio_detailed(
            application_id=application_id,
            member_id=member_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

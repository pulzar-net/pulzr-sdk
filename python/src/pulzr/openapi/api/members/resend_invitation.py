from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.resend_invitation_response import ResendInvitationResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invitation_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/members/invitations/{invitation_id}/resend".format(
            invitation_id=quote(str(invitation_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | ResendInvitationResponse | None:
    if response.status_code == 200:
        response_200 = ResendInvitationResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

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
) -> Response[Error | QuotaError | ResendInvitationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invitation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | ResendInvitationResponse]:
    """Resend an invitation

     Org admin. Not available to API keys. A fresh link, which also renews an expired invitation (409 if
    that needs a seat and none is free). The invitation's id changes; the role offered stays.

    Args:
        invitation_id (UUID):  Example: 96d243d9-3433-4cd8-ba2e-059db50dddf8.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | ResendInvitationResponse]
    """

    kwargs = _get_kwargs(
        invitation_id=invitation_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invitation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | ResendInvitationResponse | None:
    """Resend an invitation

     Org admin. Not available to API keys. A fresh link, which also renews an expired invitation (409 if
    that needs a seat and none is free). The invitation's id changes; the role offered stays.

    Args:
        invitation_id (UUID):  Example: 96d243d9-3433-4cd8-ba2e-059db50dddf8.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | ResendInvitationResponse
    """

    return sync_detailed(
        invitation_id=invitation_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    invitation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | ResendInvitationResponse]:
    """Resend an invitation

     Org admin. Not available to API keys. A fresh link, which also renews an expired invitation (409 if
    that needs a seat and none is free). The invitation's id changes; the role offered stays.

    Args:
        invitation_id (UUID):  Example: 96d243d9-3433-4cd8-ba2e-059db50dddf8.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | ResendInvitationResponse]
    """

    kwargs = _get_kwargs(
        invitation_id=invitation_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invitation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | ResendInvitationResponse | None:
    """Resend an invitation

     Org admin. Not available to API keys. A fresh link, which also renews an expired invitation (409 if
    that needs a seat and none is free). The invitation's id changes; the role offered stays.

    Args:
        invitation_id (UUID):  Example: 96d243d9-3433-4cd8-ba2e-059db50dddf8.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | ResendInvitationResponse
    """

    return (
        await asyncio_detailed(
            invitation_id=invitation_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.partner_sign_in import PartnerSignIn
from ...models.set_partner_sign_in_enabled_request import SetPartnerSignInEnabledRequest
from ...types import Response


def _get_kwargs(
    issuer_id: UUID,
    *,
    body: SetPartnerSignInEnabledRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/admin/partner-sign-ins/{issuer_id}/enabled".format(
            issuer_id=quote(str(issuer_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | PartnerSignIn | None:
    if response.status_code == 200:
        response_200 = PartnerSignIn.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | PartnerSignIn]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    issuer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetPartnerSignInEnabledRequest,
) -> Response[Error | PartnerSignIn]:
    """Turn a partner's sign-in on or off

     Pulzr staff only, as a person. On only when the check passes; the partner's address then signs its
    customers in through its issuer within a minute. Off at any time, which is the way back.

    Args:
        issuer_id (UUID):
        body (SetPartnerSignInEnabledRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PartnerSignIn]
    """

    kwargs = _get_kwargs(
        issuer_id=issuer_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    issuer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetPartnerSignInEnabledRequest,
) -> Error | PartnerSignIn | None:
    """Turn a partner's sign-in on or off

     Pulzr staff only, as a person. On only when the check passes; the partner's address then signs its
    customers in through its issuer within a minute. Off at any time, which is the way back.

    Args:
        issuer_id (UUID):
        body (SetPartnerSignInEnabledRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PartnerSignIn
    """

    return sync_detailed(
        issuer_id=issuer_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    issuer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetPartnerSignInEnabledRequest,
) -> Response[Error | PartnerSignIn]:
    """Turn a partner's sign-in on or off

     Pulzr staff only, as a person. On only when the check passes; the partner's address then signs its
    customers in through its issuer within a minute. Off at any time, which is the way back.

    Args:
        issuer_id (UUID):
        body (SetPartnerSignInEnabledRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PartnerSignIn]
    """

    kwargs = _get_kwargs(
        issuer_id=issuer_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    issuer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetPartnerSignInEnabledRequest,
) -> Error | PartnerSignIn | None:
    """Turn a partner's sign-in on or off

     Pulzr staff only, as a person. On only when the check passes; the partner's address then signs its
    customers in through its issuer within a minute. Off at any time, which is the way back.

    Args:
        issuer_id (UUID):
        body (SetPartnerSignInEnabledRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PartnerSignIn
    """

    return (
        await asyncio_detailed(
            issuer_id=issuer_id,
            client=client,
            body=body,
        )
    ).parsed

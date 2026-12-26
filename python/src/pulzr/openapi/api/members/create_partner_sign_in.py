from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.partner_sign_in import PartnerSignIn
from ...models.partner_sign_in_input import PartnerSignInInput
from ...types import Response


def _get_kwargs(
    *,
    body: PartnerSignInInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/partner-sign-ins",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | PartnerSignIn | None:
    if response.status_code == 201:
        response_201 = PartnerSignIn.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
    *,
    client: AuthenticatedClient | Client,
    body: PartnerSignInInput,
) -> Response[Error | PartnerSignIn]:
    """Add a partner's sign-in, off

     Pulzr staff only, as a person in the console. Refuses Pulzr's own realms as a partner's issuer, the
    `net` realm as its admins' issuer, and the staff console's client as its admin client. It is added
    off; turn it on with `PUT .../enabled` once its check passes.

    Args:
        body (PartnerSignInInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PartnerSignIn]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PartnerSignInInput,
) -> Error | PartnerSignIn | None:
    """Add a partner's sign-in, off

     Pulzr staff only, as a person in the console. Refuses Pulzr's own realms as a partner's issuer, the
    `net` realm as its admins' issuer, and the staff console's client as its admin client. It is added
    off; turn it on with `PUT .../enabled` once its check passes.

    Args:
        body (PartnerSignInInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PartnerSignIn
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PartnerSignInInput,
) -> Response[Error | PartnerSignIn]:
    """Add a partner's sign-in, off

     Pulzr staff only, as a person in the console. Refuses Pulzr's own realms as a partner's issuer, the
    `net` realm as its admins' issuer, and the staff console's client as its admin client. It is added
    off; turn it on with `PUT .../enabled` once its check passes.

    Args:
        body (PartnerSignInInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PartnerSignIn]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PartnerSignInInput,
) -> Error | PartnerSignIn | None:
    """Add a partner's sign-in, off

     Pulzr staff only, as a person in the console. Refuses Pulzr's own realms as a partner's issuer, the
    `net` realm as its admins' issuer, and the staff console's client as its admin client. It is added
    off; turn it on with `PUT .../enabled` once its check passes.

    Args:
        body (PartnerSignInInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PartnerSignIn
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed

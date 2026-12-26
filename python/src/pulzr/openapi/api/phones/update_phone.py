from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.phone import Phone
from ...models.update_phone_request import UpdatePhoneRequest
from ...types import Response


def _get_kwargs(
    phone_id: UUID,
    *,
    body: UpdatePhoneRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/me/phones/{phone_id}".format(
            phone_id=quote(str(phone_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Phone | None:
    if response.status_code == 200:
        response_200 = Phone.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | Phone]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    phone_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdatePhoneRequest,
) -> Response[Error | Phone]:
    """Rename a phone, or turn sign-in approval on or off

    Args:
        phone_id (UUID):
        body (UpdatePhoneRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Phone]
    """

    kwargs = _get_kwargs(
        phone_id=phone_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    phone_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdatePhoneRequest,
) -> Error | Phone | None:
    """Rename a phone, or turn sign-in approval on or off

    Args:
        phone_id (UUID):
        body (UpdatePhoneRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Phone
    """

    return sync_detailed(
        phone_id=phone_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    phone_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdatePhoneRequest,
) -> Response[Error | Phone]:
    """Rename a phone, or turn sign-in approval on or off

    Args:
        phone_id (UUID):
        body (UpdatePhoneRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Phone]
    """

    kwargs = _get_kwargs(
        phone_id=phone_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    phone_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdatePhoneRequest,
) -> Error | Phone | None:
    """Rename a phone, or turn sign-in approval on or off

    Args:
        phone_id (UUID):
        body (UpdatePhoneRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Phone
    """

    return (
        await asyncio_detailed(
            phone_id=phone_id,
            client=client,
            body=body,
        )
    ).parsed

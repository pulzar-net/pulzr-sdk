from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.grant_partner_access_request import GrantPartnerAccessRequest
from ...models.grant_partner_access_response import GrantPartnerAccessResponse
from ...types import Response


def _get_kwargs(
    alias: str,
    *,
    body: GrantPartnerAccessRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/access/{alias}/grants".format(
            alias=quote(str(alias), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GrantPartnerAccessResponse | None:
    if response.status_code == 201:
        response_201 = GrantPartnerAccessResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GrantPartnerAccessResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alias: str,
    *,
    client: AuthenticatedClient | Client,
    body: GrantPartnerAccessRequest,
) -> Response[Error | GrantPartnerAccessResponse]:
    """Give a partner's person admin or view on a sub-org

     Pulzr staff, or the partner's admins through its admin client, as a person; never the sub-org's own
    admins. By address (bound to the first sign-in that verifies it) or by the subject their sign-in
    sent. Granting again changes the role. Takes effect within a minute; audited in the sub-org's trail
    and the partner's.

    Args:
        alias (str):
        body (GrantPartnerAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GrantPartnerAccessResponse]
    """

    kwargs = _get_kwargs(
        alias=alias,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alias: str,
    *,
    client: AuthenticatedClient | Client,
    body: GrantPartnerAccessRequest,
) -> Error | GrantPartnerAccessResponse | None:
    """Give a partner's person admin or view on a sub-org

     Pulzr staff, or the partner's admins through its admin client, as a person; never the sub-org's own
    admins. By address (bound to the first sign-in that verifies it) or by the subject their sign-in
    sent. Granting again changes the role. Takes effect within a minute; audited in the sub-org's trail
    and the partner's.

    Args:
        alias (str):
        body (GrantPartnerAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GrantPartnerAccessResponse
    """

    return sync_detailed(
        alias=alias,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    alias: str,
    *,
    client: AuthenticatedClient | Client,
    body: GrantPartnerAccessRequest,
) -> Response[Error | GrantPartnerAccessResponse]:
    """Give a partner's person admin or view on a sub-org

     Pulzr staff, or the partner's admins through its admin client, as a person; never the sub-org's own
    admins. By address (bound to the first sign-in that verifies it) or by the subject their sign-in
    sent. Granting again changes the role. Takes effect within a minute; audited in the sub-org's trail
    and the partner's.

    Args:
        alias (str):
        body (GrantPartnerAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GrantPartnerAccessResponse]
    """

    kwargs = _get_kwargs(
        alias=alias,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alias: str,
    *,
    client: AuthenticatedClient | Client,
    body: GrantPartnerAccessRequest,
) -> Error | GrantPartnerAccessResponse | None:
    """Give a partner's person admin or view on a sub-org

     Pulzr staff, or the partner's admins through its admin client, as a person; never the sub-org's own
    admins. By address (bound to the first sign-in that verifies it) or by the subject their sign-in
    sent. Granting again changes the role. Takes effect within a minute; audited in the sub-org's trail
    and the partner's.

    Args:
        alias (str):
        body (GrantPartnerAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GrantPartnerAccessResponse
    """

    return (
        await asyncio_detailed(
            alias=alias,
            client=client,
            body=body,
        )
    ).parsed

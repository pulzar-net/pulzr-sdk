from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.partner_sign_in import PartnerSignIn
from ...types import Response


def _get_kwargs(
    issuer_id: UUID,
    external_org: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/admin/partner-sign-ins/{issuer_id}/org-map/{external_org}".format(
            issuer_id=quote(str(issuer_id), safe=""),
            external_org=quote(str(external_org), safe=""),
        ),
    }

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    external_org: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | PartnerSignIn]:
    """Remove a partner organization from the org map

     Pulzr staff only, as a person.

    Args:
        issuer_id (UUID):
        external_org (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PartnerSignIn]
    """

    kwargs = _get_kwargs(
        issuer_id=issuer_id,
        external_org=external_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    issuer_id: UUID,
    external_org: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | PartnerSignIn | None:
    """Remove a partner organization from the org map

     Pulzr staff only, as a person.

    Args:
        issuer_id (UUID):
        external_org (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PartnerSignIn
    """

    return sync_detailed(
        issuer_id=issuer_id,
        external_org=external_org,
        client=client,
    ).parsed


async def asyncio_detailed(
    issuer_id: UUID,
    external_org: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | PartnerSignIn]:
    """Remove a partner organization from the org map

     Pulzr staff only, as a person.

    Args:
        issuer_id (UUID):
        external_org (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PartnerSignIn]
    """

    kwargs = _get_kwargs(
        issuer_id=issuer_id,
        external_org=external_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    issuer_id: UUID,
    external_org: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | PartnerSignIn | None:
    """Remove a partner organization from the org map

     Pulzr staff only, as a person.

    Args:
        issuer_id (UUID):
        external_org (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PartnerSignIn
    """

    return (
        await asyncio_detailed(
            issuer_id=issuer_id,
            external_org=external_org,
            client=client,
        )
    ).parsed

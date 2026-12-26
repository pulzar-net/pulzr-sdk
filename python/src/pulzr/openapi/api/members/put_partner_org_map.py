from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.partner_sign_in import PartnerSignIn
from ...models.put_partner_org_map_request import PutPartnerOrgMapRequest
from ...types import Response


def _get_kwargs(
    issuer_id: UUID,
    external_org: str,
    *,
    body: PutPartnerOrgMapRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/admin/partner-sign-ins/{issuer_id}/org-map/{external_org}".format(
            issuer_id=quote(str(issuer_id), safe=""),
            external_org=quote(str(external_org), safe=""),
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
    body: PutPartnerOrgMapRequest,
) -> Response[Error | PartnerSignIn]:
    """Map a partner organization onto one of its sub-orgs

     Pulzr staff only, as a person. A grant on that sub-org then counts only while the person's token
    still names this partner organization. It narrows; it never grants. Refused onto the partner itself
    or an organization outside its tree.

    Args:
        issuer_id (UUID):
        external_org (str):
        body (PutPartnerOrgMapRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PartnerSignIn]
    """

    kwargs = _get_kwargs(
        issuer_id=issuer_id,
        external_org=external_org,
        body=body,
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
    body: PutPartnerOrgMapRequest,
) -> Error | PartnerSignIn | None:
    """Map a partner organization onto one of its sub-orgs

     Pulzr staff only, as a person. A grant on that sub-org then counts only while the person's token
    still names this partner organization. It narrows; it never grants. Refused onto the partner itself
    or an organization outside its tree.

    Args:
        issuer_id (UUID):
        external_org (str):
        body (PutPartnerOrgMapRequest):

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
        body=body,
    ).parsed


async def asyncio_detailed(
    issuer_id: UUID,
    external_org: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutPartnerOrgMapRequest,
) -> Response[Error | PartnerSignIn]:
    """Map a partner organization onto one of its sub-orgs

     Pulzr staff only, as a person. A grant on that sub-org then counts only while the person's token
    still names this partner organization. It narrows; it never grants. Refused onto the partner itself
    or an organization outside its tree.

    Args:
        issuer_id (UUID):
        external_org (str):
        body (PutPartnerOrgMapRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PartnerSignIn]
    """

    kwargs = _get_kwargs(
        issuer_id=issuer_id,
        external_org=external_org,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    issuer_id: UUID,
    external_org: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutPartnerOrgMapRequest,
) -> Error | PartnerSignIn | None:
    """Map a partner organization onto one of its sub-orgs

     Pulzr staff only, as a person. A grant on that sub-org then counts only while the person's token
    still names this partner organization. It narrows; it never grants. Refused onto the partner itself
    or an organization outside its tree.

    Args:
        issuer_id (UUID):
        external_org (str):
        body (PutPartnerOrgMapRequest):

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
            body=body,
        )
    ).parsed

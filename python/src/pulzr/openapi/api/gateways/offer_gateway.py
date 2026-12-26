from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.gateway_transfer import GatewayTransfer
from ...models.offer_gateway_request import OfferGatewayRequest
from ...models.offer_gateway_response_200 import OfferGatewayResponse200
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    body: OfferGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/gateways/{gateway_id}/transfer".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError | None:
    if response.status_code == 200:
        response_200 = OfferGatewayResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = GatewayTransfer.from_dict(response.json())

        return response_202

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
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: OfferGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError]:
    """Offer a gateway to another organization

     Org admin of the owner, or network staff. Nothing moves until an
    admin of `toOrg` accepts; an offer lapses after seven days.
    `confirm` repeats the gateway EUI. One open offer per gateway. Staff
    may instead send `orgId` to move it at once (200, the move's
    result), recorded as an accepted transfer. A gateway no organization
    owns is offered by staff with `byStaff` set, and only staff cancel
    that offer.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (OfferGatewayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: OfferGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError | None:
    """Offer a gateway to another organization

     Org admin of the owner, or network staff. Nothing moves until an
    admin of `toOrg` accepts; an offer lapses after seven days.
    `confirm` repeats the gateway EUI. One open offer per gateway. Staff
    may instead send `orgId` to move it at once (200, the move's
    result), recorded as an accepted transfer. A gateway no organization
    owns is offered by staff with `byStaff` set, and only staff cancel
    that offer.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (OfferGatewayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: OfferGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError]:
    """Offer a gateway to another organization

     Org admin of the owner, or network staff. Nothing moves until an
    admin of `toOrg` accepts; an offer lapses after seven days.
    `confirm` repeats the gateway EUI. One open offer per gateway. Staff
    may instead send `orgId` to move it at once (200, the move's
    result), recorded as an accepted transfer. A gateway no organization
    owns is offered by staff with `byStaff` set, and only staff cancel
    that offer.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (OfferGatewayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: OfferGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError | None:
    """Offer a gateway to another organization

     Org admin of the owner, or network staff. Nothing moves until an
    admin of `toOrg` accepts; an offer lapses after seven days.
    `confirm` repeats the gateway EUI. One open offer per gateway. Staff
    may instead send `orgId` to move it at once (200, the move's
    result), recorded as an accepted transfer. A gateway no organization
    owns is offered by staff with `byStaff` set, and only staff cancel
    that offer.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (OfferGatewayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GatewayTransfer | OfferGatewayResponse200 | QuotaError
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

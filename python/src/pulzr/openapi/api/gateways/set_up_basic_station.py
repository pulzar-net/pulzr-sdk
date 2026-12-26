from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.basic_station_bundle import BasicStationBundle
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.set_up_basic_station_request import SetUpBasicStationRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    body: SetUpBasicStationRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateways/{gateway_id}/basic-station/setup".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BasicStationBundle | Error | QuotaError | None:
    if response.status_code == 201:
        response_201 = BasicStationBundle.from_dict(response.json())

        return response_201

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
) -> Response[BasicStationBundle | Error | QuotaError]:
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
    body: SetUpBasicStationRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[BasicStationBundle | Error | QuotaError]:
    """Issue a credential bundle

     For a gateway with no working credentials: new, or revoked. A
    gateway that has some is a 409; rotate those instead. The bundle is
    returned once.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (SetUpBasicStationRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BasicStationBundle | Error | QuotaError]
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
    body: SetUpBasicStationRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> BasicStationBundle | Error | QuotaError | None:
    """Issue a credential bundle

     For a gateway with no working credentials: new, or revoked. A
    gateway that has some is a 409; rotate those instead. The bundle is
    returned once.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (SetUpBasicStationRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BasicStationBundle | Error | QuotaError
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
    body: SetUpBasicStationRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[BasicStationBundle | Error | QuotaError]:
    """Issue a credential bundle

     For a gateway with no working credentials: new, or revoked. A
    gateway that has some is a 409; rotate those instead. The bundle is
    returned once.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (SetUpBasicStationRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BasicStationBundle | Error | QuotaError]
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
    body: SetUpBasicStationRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> BasicStationBundle | Error | QuotaError | None:
    """Issue a credential bundle

     For a gateway with no working credentials: new, or revoked. A
    gateway that has some is a 409; rotate those instead. The bundle is
    returned once.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (SetUpBasicStationRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BasicStationBundle | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

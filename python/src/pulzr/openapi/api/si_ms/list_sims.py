from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_sims_response import ListSimsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: UUID | Unset = UNSET,
    org: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = str(network)
    params["network"] = json_network

    json_org: str | Unset = UNSET
    if not isinstance(org, Unset):
        json_org = str(org)
    params["org"] = json_org

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sims",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListSimsResponse | None:
    if response.status_code == 200:
        response_200 = ListSimsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListSimsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: UUID | Unset = UNSET,
    org: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListSimsResponse]:
    """The organization's SIMs, each with the gateway it pays for

     The SIMs in the organization's gateways and every SIM on its own
    cellular network; for a person, those of the sub-orgs it manages
    too, each read-only here and acted on from inside its sub-org.
    `org` on each names whose it is. `can` on each says what the
    caller may do: `read`, `manage` (enable, disable, rename,
    IMEI-lock, reset), and `console` (its device's web UI, a person
    only). `orphaned` lists the org's gateways bound to an ICCID the
    account no longer returns.

    Args:
        network (UUID | Unset):
        org (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSimsResponse]
    """

    kwargs = _get_kwargs(
        network=network,
        org=org,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: UUID | Unset = UNSET,
    org: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListSimsResponse | None:
    """The organization's SIMs, each with the gateway it pays for

     The SIMs in the organization's gateways and every SIM on its own
    cellular network; for a person, those of the sub-orgs it manages
    too, each read-only here and acted on from inside its sub-org.
    `org` on each names whose it is. `can` on each says what the
    caller may do: `read`, `manage` (enable, disable, rename,
    IMEI-lock, reset), and `console` (its device's web UI, a person
    only). `orphaned` lists the org's gateways bound to an ICCID the
    account no longer returns.

    Args:
        network (UUID | Unset):
        org (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSimsResponse
    """

    return sync_detailed(
        client=client,
        network=network,
        org=org,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: UUID | Unset = UNSET,
    org: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListSimsResponse]:
    """The organization's SIMs, each with the gateway it pays for

     The SIMs in the organization's gateways and every SIM on its own
    cellular network; for a person, those of the sub-orgs it manages
    too, each read-only here and acted on from inside its sub-org.
    `org` on each names whose it is. `can` on each says what the
    caller may do: `read`, `manage` (enable, disable, rename,
    IMEI-lock, reset), and `console` (its device's web UI, a person
    only). `orphaned` lists the org's gateways bound to an ICCID the
    account no longer returns.

    Args:
        network (UUID | Unset):
        org (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSimsResponse]
    """

    kwargs = _get_kwargs(
        network=network,
        org=org,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: UUID | Unset = UNSET,
    org: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListSimsResponse | None:
    """The organization's SIMs, each with the gateway it pays for

     The SIMs in the organization's gateways and every SIM on its own
    cellular network; for a person, those of the sub-orgs it manages
    too, each read-only here and acted on from inside its sub-org.
    `org` on each names whose it is. `can` on each says what the
    caller may do: `read`, `manage` (enable, disable, rename,
    IMEI-lock, reset), and `console` (its device's web UI, a person
    only). `orphaned` lists the org's gateways bound to an ICCID the
    account no longer returns.

    Args:
        network (UUID | Unset):
        org (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSimsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            org=org,
            x_active_org=x_active_org,
        )
    ).parsed

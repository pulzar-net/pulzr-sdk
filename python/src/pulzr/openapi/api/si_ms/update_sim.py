from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.update_sim_request import UpdateSimRequest
from ...models.update_sim_response_200 import UpdateSimResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    iccid: str,
    *,
    body: UpdateSimRequest,
    network: UUID | Unset = UNSET,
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

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/sims/{iccid}".format(
            iccid=quote(str(iccid), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | UpdateSimResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateSimResponse200.from_dict(response.json())

        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | UpdateSimResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    iccid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSimRequest,
    network: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | UpdateSimResponse200]:
    """Enable, disable, IMEI-lock or rename a SIM

     Org admin of the SIM's organization. Disabling takes its gateway off
    the cellular network.

    Args:
        iccid (str):
        network (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateSimRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateSimResponse200]
    """

    kwargs = _get_kwargs(
        iccid=iccid,
        body=body,
        network=network,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    iccid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSimRequest,
    network: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | UpdateSimResponse200 | None:
    """Enable, disable, IMEI-lock or rename a SIM

     Org admin of the SIM's organization. Disabling takes its gateway off
    the cellular network.

    Args:
        iccid (str):
        network (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateSimRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateSimResponse200
    """

    return sync_detailed(
        iccid=iccid,
        client=client,
        body=body,
        network=network,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    iccid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSimRequest,
    network: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | UpdateSimResponse200]:
    """Enable, disable, IMEI-lock or rename a SIM

     Org admin of the SIM's organization. Disabling takes its gateway off
    the cellular network.

    Args:
        iccid (str):
        network (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateSimRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateSimResponse200]
    """

    kwargs = _get_kwargs(
        iccid=iccid,
        body=body,
        network=network,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    iccid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSimRequest,
    network: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | UpdateSimResponse200 | None:
    """Enable, disable, IMEI-lock or rename a SIM

     Org admin of the SIM's organization. Disabling takes its gateway off
    the cellular network.

    Args:
        iccid (str):
        network (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateSimRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateSimResponse200
    """

    return (
        await asyncio_detailed(
            iccid=iccid,
            client=client,
            body=body,
            network=network,
            x_active_org=x_active_org,
        )
    ).parsed

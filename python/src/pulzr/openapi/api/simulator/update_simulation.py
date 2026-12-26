from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.simulation import Simulation
from ...models.update_simulation_request import UpdateSimulationRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    simulation_id: UUID,
    *,
    body: UpdateSimulationRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/simulator/simulations/{simulation_id}".format(
            simulation_id=quote(str(simulation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Simulation | None:
    if response.status_code == 200:
        response_200 = Simulation.from_dict(response.json())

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
) -> Response[Error | Simulation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    simulation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSimulationRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Simulation]:
    """Rename, pause, resume, re-time, change behaviours or extend

     Resuming reports at once; a shorter interval takes effect from the next report. `extendHours` sets
    the expiry that many hours from now.

    Args:
        simulation_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Simulation]
    """

    kwargs = _get_kwargs(
        simulation_id=simulation_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    simulation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSimulationRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | Simulation | None:
    """Rename, pause, resume, re-time, change behaviours or extend

     Resuming reports at once; a shorter interval takes effect from the next report. `extendHours` sets
    the expiry that many hours from now.

    Args:
        simulation_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Simulation
    """

    return sync_detailed(
        simulation_id=simulation_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    simulation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSimulationRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Simulation]:
    """Rename, pause, resume, re-time, change behaviours or extend

     Resuming reports at once; a shorter interval takes effect from the next report. `extendHours` sets
    the expiry that many hours from now.

    Args:
        simulation_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Simulation]
    """

    kwargs = _get_kwargs(
        simulation_id=simulation_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    simulation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSimulationRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | Simulation | None:
    """Rename, pause, resume, re-time, change behaviours or extend

     Resuming reports at once; a shorter interval takes effect from the next report. `extendHours` sets
    the expiry that many hours from now.

    Args:
        simulation_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Simulation
    """

    return (
        await asyncio_detailed(
            simulation_id=simulation_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

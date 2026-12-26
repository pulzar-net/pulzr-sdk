from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent import Agent
from ...models.agent_create import AgentCreate
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: AgentCreate,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agents",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Agent | Error | None:
    if response.status_code == 201:
        response_201 = Agent.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Agent | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AgentCreate,
    x_active_org: str | Unset = UNSET,
) -> Response[Agent | Error]:
    """Create a background agent

     Org admin. Fields left out come from `template`. The agent acts through an API key the creator owns,
    made here; its scopes follow `autonomy`: `observe` and `propose` hold read scopes only (a proposal
    runs
    with the approver's credential), `act` holds what `scopes` names. Every agent key also holds
    `account:read` and `agents:write` (to file findings). Created with an API key, that key must hold
    every scope
    the agent's key would, `account:read` included (403). `org:admin` needs an org admin. A schedule
    fires at most every 15
    minutes; `debounceMinutes` is 5 to 10080.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AgentCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Agent | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AgentCreate,
    x_active_org: str | Unset = UNSET,
) -> Agent | Error | None:
    """Create a background agent

     Org admin. Fields left out come from `template`. The agent acts through an API key the creator owns,
    made here; its scopes follow `autonomy`: `observe` and `propose` hold read scopes only (a proposal
    runs
    with the approver's credential), `act` holds what `scopes` names. Every agent key also holds
    `account:read` and `agents:write` (to file findings). Created with an API key, that key must hold
    every scope
    the agent's key would, `account:read` included (403). `org:admin` needs an org admin. A schedule
    fires at most every 15
    minutes; `debounceMinutes` is 5 to 10080.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AgentCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Agent | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AgentCreate,
    x_active_org: str | Unset = UNSET,
) -> Response[Agent | Error]:
    """Create a background agent

     Org admin. Fields left out come from `template`. The agent acts through an API key the creator owns,
    made here; its scopes follow `autonomy`: `observe` and `propose` hold read scopes only (a proposal
    runs
    with the approver's credential), `act` holds what `scopes` names. Every agent key also holds
    `account:read` and `agents:write` (to file findings). Created with an API key, that key must hold
    every scope
    the agent's key would, `account:read` included (403). `org:admin` needs an org admin. A schedule
    fires at most every 15
    minutes; `debounceMinutes` is 5 to 10080.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AgentCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Agent | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AgentCreate,
    x_active_org: str | Unset = UNSET,
) -> Agent | Error | None:
    """Create a background agent

     Org admin. Fields left out come from `template`. The agent acts through an API key the creator owns,
    made here; its scopes follow `autonomy`: `observe` and `propose` hold read scopes only (a proposal
    runs
    with the approver's credential), `act` holds what `scopes` names. Every agent key also holds
    `account:read` and `agents:write` (to file findings). Created with an API key, that key must hold
    every scope
    the agent's key would, `account:read` included (403). `org:admin` needs an org admin. A schedule
    fires at most every 15
    minutes; `debounceMinutes` is 5 to 10080.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AgentCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Agent | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

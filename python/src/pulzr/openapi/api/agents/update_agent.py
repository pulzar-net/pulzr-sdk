from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent import Agent
from ...models.agent_update import AgentUpdate
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: UUID,
    *,
    body: AgentUpdate,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/agents/{agent_id}".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Agent | Error | None:
    if response.status_code == 200:
        response_200 = Agent.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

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
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AgentUpdate,
    x_active_org: str | Unset = UNSET,
) -> Response[Agent | Error]:
    """Change a background agent

     Org admin. Any subset of the create fields except `template`. Changing `scopes` or `autonomy`
    changes the
    agent's key within a minute. Checked against the caller's key as for create.

    Args:
        agent_id (UUID):  Example: c4e6a8b0-1d3f-4b5d-9f7a-3c5e7a9b1d2f.
        x_active_org (str | Unset):  Example: usc.
        body (AgentUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Agent | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AgentUpdate,
    x_active_org: str | Unset = UNSET,
) -> Agent | Error | None:
    """Change a background agent

     Org admin. Any subset of the create fields except `template`. Changing `scopes` or `autonomy`
    changes the
    agent's key within a minute. Checked against the caller's key as for create.

    Args:
        agent_id (UUID):  Example: c4e6a8b0-1d3f-4b5d-9f7a-3c5e7a9b1d2f.
        x_active_org (str | Unset):  Example: usc.
        body (AgentUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Agent | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AgentUpdate,
    x_active_org: str | Unset = UNSET,
) -> Response[Agent | Error]:
    """Change a background agent

     Org admin. Any subset of the create fields except `template`. Changing `scopes` or `autonomy`
    changes the
    agent's key within a minute. Checked against the caller's key as for create.

    Args:
        agent_id (UUID):  Example: c4e6a8b0-1d3f-4b5d-9f7a-3c5e7a9b1d2f.
        x_active_org (str | Unset):  Example: usc.
        body (AgentUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Agent | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AgentUpdate,
    x_active_org: str | Unset = UNSET,
) -> Agent | Error | None:
    """Change a background agent

     Org admin. Any subset of the create fields except `template`. Changing `scopes` or `autonomy`
    changes the
    agent's key within a minute. Checked against the caller's key as for create.

    Args:
        agent_id (UUID):  Example: c4e6a8b0-1d3f-4b5d-9f7a-3c5e7a9b1d2f.
        x_active_org (str | Unset):  Example: usc.
        body (AgentUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Agent | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

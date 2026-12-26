from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_findings_response import ListFindingsResponse
from ...models.list_findings_severity import (
    ListFindingsSeverity,
)
from ...models.list_findings_status import (
    ListFindingsStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListFindingsStatus | Unset = UNSET,
    severity: ListFindingsSeverity | Unset = UNSET,
    agent: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_severity: str | Unset = UNSET
    if not isinstance(severity, Unset):
        json_severity = severity

    params["severity"] = json_severity

    json_agent: str | Unset = UNSET
    if not isinstance(agent, Unset):
        json_agent = str(agent)
    params["agent"] = json_agent

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/findings",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListFindingsResponse | None:
    if response.status_code == 200:
        response_200 = ListFindingsResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListFindingsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ListFindingsStatus | Unset = UNSET,
    severity: ListFindingsSeverity | Unset = UNSET,
    agent: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListFindingsResponse]:
    """Findings

     Newest first, up to 500.

    Args:
        status (ListFindingsStatus | Unset):
        severity (ListFindingsSeverity | Unset):
        agent (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListFindingsResponse]
    """

    kwargs = _get_kwargs(
        status=status,
        severity=severity,
        agent=agent,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: ListFindingsStatus | Unset = UNSET,
    severity: ListFindingsSeverity | Unset = UNSET,
    agent: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListFindingsResponse | None:
    """Findings

     Newest first, up to 500.

    Args:
        status (ListFindingsStatus | Unset):
        severity (ListFindingsSeverity | Unset):
        agent (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListFindingsResponse
    """

    return sync_detailed(
        client=client,
        status=status,
        severity=severity,
        agent=agent,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ListFindingsStatus | Unset = UNSET,
    severity: ListFindingsSeverity | Unset = UNSET,
    agent: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListFindingsResponse]:
    """Findings

     Newest first, up to 500.

    Args:
        status (ListFindingsStatus | Unset):
        severity (ListFindingsSeverity | Unset):
        agent (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListFindingsResponse]
    """

    kwargs = _get_kwargs(
        status=status,
        severity=severity,
        agent=agent,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: ListFindingsStatus | Unset = UNSET,
    severity: ListFindingsSeverity | Unset = UNSET,
    agent: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListFindingsResponse | None:
    """Findings

     Newest first, up to 500.

    Args:
        status (ListFindingsStatus | Unset):
        severity (ListFindingsSeverity | Unset):
        agent (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListFindingsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            severity=severity,
            agent=agent,
            x_active_org=x_active_org,
        )
    ).parsed

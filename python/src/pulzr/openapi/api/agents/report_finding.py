from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.finding import Finding
from ...models.finding_report import FindingReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: FindingReport,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agents/findings/report",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Finding | None:
    if response.status_code == 200:
        response_200 = Finding.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Finding.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | Finding]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: FindingReport,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Finding]:
    """File a finding (agent keys only)

     Only an agent's own API key, during a run; a person's key or sign-in is refused (403). Reporting the
    same
    `subject` while the earlier finding is unresolved updates and reopens it (200) rather than adding
    another
    (201). Emits `agent.finding`. A finding newly `critical` is emailed to the agent's owner.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (FindingReport):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Finding]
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
    body: FindingReport,
    x_active_org: str | Unset = UNSET,
) -> Error | Finding | None:
    """File a finding (agent keys only)

     Only an agent's own API key, during a run; a person's key or sign-in is refused (403). Reporting the
    same
    `subject` while the earlier finding is unresolved updates and reopens it (200) rather than adding
    another
    (201). Emits `agent.finding`. A finding newly `critical` is emailed to the agent's owner.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (FindingReport):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Finding
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: FindingReport,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Finding]:
    """File a finding (agent keys only)

     Only an agent's own API key, during a run; a person's key or sign-in is refused (403). Reporting the
    same
    `subject` while the earlier finding is unresolved updates and reopens it (200) rather than adding
    another
    (201). Emits `agent.finding`. A finding newly `critical` is emailed to the agent's owner.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (FindingReport):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Finding]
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
    body: FindingReport,
    x_active_org: str | Unset = UNSET,
) -> Error | Finding | None:
    """File a finding (agent keys only)

     Only an agent's own API key, during a run; a person's key or sign-in is refused (403). Reporting the
    same
    `subject` while the earlier finding is unresolved updates and reopens it (200) rather than adding
    another
    (201). Emits `agent.finding`. A finding newly `critical` is emailed to the agent's owner.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (FindingReport):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Finding
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

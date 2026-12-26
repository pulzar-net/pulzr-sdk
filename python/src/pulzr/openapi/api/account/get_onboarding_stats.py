from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_onboarding_stats_response import GetOnboardingStatsResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/stats/onboarding",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GetOnboardingStatsResponse | None:
    if response.status_code == 200:
        response_200 = GetOnboardingStatsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GetOnboardingStatsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetOnboardingStatsResponse]:
    """Time to first reading

     Unauthenticated and aggregate only. Seconds from starting onboarding to a sensor's first decoded
    uplink, across every organization, for sessions that went live in the last 30 days. Both times are
    null while `count` is 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetOnboardingStatsResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetOnboardingStatsResponse | None:
    """Time to first reading

     Unauthenticated and aggregate only. Seconds from starting onboarding to a sensor's first decoded
    uplink, across every organization, for sessions that went live in the last 30 days. Both times are
    null while `count` is 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetOnboardingStatsResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetOnboardingStatsResponse]:
    """Time to first reading

     Unauthenticated and aggregate only. Seconds from starting onboarding to a sensor's first decoded
    uplink, across every organization, for sessions that went live in the last 30 days. Both times are
    null while `count` is 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetOnboardingStatsResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetOnboardingStatsResponse | None:
    """Time to first reading

     Unauthenticated and aggregate only. Seconds from starting onboarding to a sensor's first decoded
    uplink, across every organization, for sessions that went live in the last 30 days. Both times are
    null while `count` is 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetOnboardingStatsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed

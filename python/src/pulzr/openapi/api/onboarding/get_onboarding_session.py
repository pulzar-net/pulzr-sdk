from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.onboarding_session import OnboardingSession
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/onboarding/sessions/{session_id}".format(
            session_id=quote(str(session_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | OnboardingSession | None:
    if response.status_code == 200:
        response_200 = OnboardingSession.from_dict(response.json())

        return response_200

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
) -> Response[Error | OnboardingSession]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | OnboardingSession]:
    """One onboarding session

     Reading a session settles it: a first join or uplink since registration is recorded, and a working
    session that stopped moving for 15 minutes is marked failed ("Interrupted").

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OnboardingSession]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | OnboardingSession | None:
    """One onboarding session

     Reading a session settles it: a first join or uplink since registration is recorded, and a working
    session that stopped moving for 15 minutes is marked failed ("Interrupted").

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OnboardingSession
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | OnboardingSession]:
    """One onboarding session

     Reading a session settles it: a first join or uplink since registration is recorded, and a working
    session that stopped moving for 15 minutes is marked failed ("Interrupted").

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OnboardingSession]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | OnboardingSession | None:
    """One onboarding session

     Reading a session settles it: a first join or uplink since registration is recorded, and a working
    session that stopped moving for 15 minutes is marked failed ("Interrupted").

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OnboardingSession
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

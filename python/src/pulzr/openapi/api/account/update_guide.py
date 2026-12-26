from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.guide_change import GuideChange
from ...models.guide_person import GuidePerson
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: GuideChange,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/guide",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GuidePerson | None:
    if response.status_code == 200:
        response_200 = GuidePerson.from_dict(response.json())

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
) -> Response[Error | GuidePerson]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GuideChange,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GuidePerson]:
    """Change what you said about the setup guide

     Any of goals, tours, skipped and closed; a field left out keeps its value. Per person and
    organization. Not available to API keys.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (GuideChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GuidePerson]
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
    body: GuideChange,
    x_active_org: str | Unset = UNSET,
) -> Error | GuidePerson | None:
    """Change what you said about the setup guide

     Any of goals, tours, skipped and closed; a field left out keeps its value. Per person and
    organization. Not available to API keys.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (GuideChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GuidePerson
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GuideChange,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GuidePerson]:
    """Change what you said about the setup guide

     Any of goals, tours, skipped and closed; a field left out keeps its value. Per person and
    organization. Not available to API keys.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (GuideChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GuidePerson]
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
    body: GuideChange,
    x_active_org: str | Unset = UNSET,
) -> Error | GuidePerson | None:
    """Change what you said about the setup guide

     Any of goals, tours, skipped and closed; a field left out keeps its value. Per person and
    organization. Not available to API keys.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (GuideChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GuidePerson
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.search_onboarding_catalog_response import SearchOnboardingCatalogResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["q"] = q

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/onboarding/catalog",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SearchOnboardingCatalogResponse | None:
    if response.status_code == 200:
        response_200 = SearchOnboardingCatalogResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | SearchOnboardingCatalogResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SearchOnboardingCatalogResponse]:
    """Search what can be onboarded without generating

     This organization's types, Pulzr's, and, when `q` is given, The Things Network's device repository.
    `ready` means a device registered now would decode. `repositoryError` says why repository hits are
    missing, when they are.

    Args:
        q (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchOnboardingCatalogResponse]
    """

    kwargs = _get_kwargs(
        q=q,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | SearchOnboardingCatalogResponse | None:
    """Search what can be onboarded without generating

     This organization's types, Pulzr's, and, when `q` is given, The Things Network's device repository.
    `ready` means a device registered now would decode. `repositoryError` says why repository hits are
    missing, when they are.

    Args:
        q (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchOnboardingCatalogResponse
    """

    return sync_detailed(
        client=client,
        q=q,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SearchOnboardingCatalogResponse]:
    """Search what can be onboarded without generating

     This organization's types, Pulzr's, and, when `q` is given, The Things Network's device repository.
    `ready` means a device registered now would decode. `repositoryError` says why repository hits are
    missing, when they are.

    Args:
        q (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchOnboardingCatalogResponse]
    """

    kwargs = _get_kwargs(
        q=q,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | SearchOnboardingCatalogResponse | None:
    """Search what can be onboarded without generating

     This organization's types, Pulzr's, and, when `q` is given, The Things Network's device repository.
    `ready` means a device registered now would decode. `repositoryError` says why repository hits are
    missing, when they are.

    Args:
        q (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchOnboardingCatalogResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            q=q,
            x_active_org=x_active_org,
        )
    ).parsed

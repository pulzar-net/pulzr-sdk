from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_roaming_policy_profiles import (
    GetRoamingPolicyProfiles,
)
from ...models.roaming_policy import RoamingPolicy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    profiles: GetRoamingPolicyProfiles | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_profiles: str | Unset = UNSET
    if not isinstance(profiles, Unset):
        json_profiles = profiles

    params["profiles"] = json_profiles

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/roaming/policy",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | RoamingPolicy | None:
    if response.status_code == 200:
        response_200 = RoamingPolicy.from_dict(response.json())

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
) -> Response[Error | RoamingPolicy]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    profiles: GetRoamingPolicyProfiles | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RoamingPolicy]:
    """Whether this org's devices may roam

     Whether partner networks' gateways may carry this org's devices. The LNS enforces it per device
    profile (`allowRoaming`, covering uplink, downlink and join together), so `profiles` lists each one
    in the org's tenant and `inSync` says whether they all match. `profiles` and `inSync` are null
    unless `profiles=1` is asked for (one LNS call per profile) or when the LNS could not be read.
    `available` is false while this network has no routable NetID or no partner, when the setting has no
    effect yet.

    Args:
        profiles (GetRoamingPolicyProfiles | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RoamingPolicy]
    """

    kwargs = _get_kwargs(
        profiles=profiles,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    profiles: GetRoamingPolicyProfiles | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | RoamingPolicy | None:
    """Whether this org's devices may roam

     Whether partner networks' gateways may carry this org's devices. The LNS enforces it per device
    profile (`allowRoaming`, covering uplink, downlink and join together), so `profiles` lists each one
    in the org's tenant and `inSync` says whether they all match. `profiles` and `inSync` are null
    unless `profiles=1` is asked for (one LNS call per profile) or when the LNS could not be read.
    `available` is false while this network has no routable NetID or no partner, when the setting has no
    effect yet.

    Args:
        profiles (GetRoamingPolicyProfiles | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RoamingPolicy
    """

    return sync_detailed(
        client=client,
        profiles=profiles,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    profiles: GetRoamingPolicyProfiles | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RoamingPolicy]:
    """Whether this org's devices may roam

     Whether partner networks' gateways may carry this org's devices. The LNS enforces it per device
    profile (`allowRoaming`, covering uplink, downlink and join together), so `profiles` lists each one
    in the org's tenant and `inSync` says whether they all match. `profiles` and `inSync` are null
    unless `profiles=1` is asked for (one LNS call per profile) or when the LNS could not be read.
    `available` is false while this network has no routable NetID or no partner, when the setting has no
    effect yet.

    Args:
        profiles (GetRoamingPolicyProfiles | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RoamingPolicy]
    """

    kwargs = _get_kwargs(
        profiles=profiles,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    profiles: GetRoamingPolicyProfiles | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | RoamingPolicy | None:
    """Whether this org's devices may roam

     Whether partner networks' gateways may carry this org's devices. The LNS enforces it per device
    profile (`allowRoaming`, covering uplink, downlink and join together), so `profiles` lists each one
    in the org's tenant and `inSync` says whether they all match. `profiles` and `inSync` are null
    unless `profiles=1` is asked for (one LNS call per profile) or when the LNS could not be read.
    `available` is false while this network has no routable NetID or no partner, when the setting has no
    effect yet.

    Args:
        profiles (GetRoamingPolicyProfiles | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RoamingPolicy
    """

    return (
        await asyncio_detailed(
            client=client,
            profiles=profiles,
            x_active_org=x_active_org,
        )
    ).parsed

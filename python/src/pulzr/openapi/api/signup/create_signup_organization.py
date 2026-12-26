from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_signup_organization_request import CreateSignupOrganizationRequest
from ...models.error import Error
from ...models.signup_error import SignupError
from ...models.signup_result import SignupResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateSignupOrganizationRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/signup/organization",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SignupError | SignupResult | None:
    if response.status_code == 200:
        response_200 = SignupResult.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = SignupResult.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = SignupError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = SignupError.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 502:
        response_502 = SignupError.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SignupError | SignupResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSignupOrganizationRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SignupError | SignupResult]:
    """Create my organization

     A person signed in to the `net` realm with a verified email, not staff, not an API key or platform
    client (403). Creates the organization, its LNS tenant and a first application, and makes the caller
    its
    admin. Sending the same alias again resumes a failed attempt, or returns the finished one (200).

    The caller's token predates the organization: refresh it before acting there (`refreshToken` true).
    Ten attempts an hour per person.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateSignupOrganizationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SignupError | SignupResult]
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
    body: CreateSignupOrganizationRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | SignupError | SignupResult | None:
    """Create my organization

     A person signed in to the `net` realm with a verified email, not staff, not an API key or platform
    client (403). Creates the organization, its LNS tenant and a first application, and makes the caller
    its
    admin. Sending the same alias again resumes a failed attempt, or returns the finished one (200).

    The caller's token predates the organization: refresh it before acting there (`refreshToken` true).
    Ten attempts an hour per person.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateSignupOrganizationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SignupError | SignupResult
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSignupOrganizationRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SignupError | SignupResult]:
    """Create my organization

     A person signed in to the `net` realm with a verified email, not staff, not an API key or platform
    client (403). Creates the organization, its LNS tenant and a first application, and makes the caller
    its
    admin. Sending the same alias again resumes a failed attempt, or returns the finished one (200).

    The caller's token predates the organization: refresh it before acting there (`refreshToken` true).
    Ten attempts an hour per person.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateSignupOrganizationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SignupError | SignupResult]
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
    body: CreateSignupOrganizationRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | SignupError | SignupResult | None:
    """Create my organization

     A person signed in to the `net` realm with a verified email, not staff, not an API key or platform
    client (403). Creates the organization, its LNS tenant and a first application, and makes the caller
    its
    admin. Sending the same alias again resumes a failed attempt, or returns the finished one (200).

    The caller's token predates the organization: refresh it before acting there (`refreshToken` true).
    Ten attempts an hour per person.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateSignupOrganizationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SignupError | SignupResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

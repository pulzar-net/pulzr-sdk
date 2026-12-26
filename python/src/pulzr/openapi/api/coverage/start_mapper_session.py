from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.mapper_session import MapperSession
from ...models.quota_error import QuotaError
from ...models.start_mapper_session_request import StartMapperSessionRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: StartMapperSessionRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/coverage/sessions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MapperSession | QuotaError | None:
    if response.status_code == 200:
        response_200 = MapperSession.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = MapperSession.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MapperSession | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StartMapperSessionRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | MapperSession | QuotaError]:
    """Start mapping coverage with a device

     Positions posted to the session are matched to the device's uplinks heard within 15 seconds of each.
    Your own open session for the device is resumed (200); someone else's is a 409. A session with no
    position for 10 minutes closes itself, and its track is deleted an hour after it ends.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (StartMapperSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MapperSession | QuotaError]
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
    body: StartMapperSessionRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | MapperSession | QuotaError | None:
    """Start mapping coverage with a device

     Positions posted to the session are matched to the device's uplinks heard within 15 seconds of each.
    Your own open session for the device is resumed (200); someone else's is a 409. A session with no
    position for 10 minutes closes itself, and its track is deleted an hour after it ends.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (StartMapperSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MapperSession | QuotaError
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StartMapperSessionRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | MapperSession | QuotaError]:
    """Start mapping coverage with a device

     Positions posted to the session are matched to the device's uplinks heard within 15 seconds of each.
    Your own open session for the device is resumed (200); someone else's is a 409. A session with no
    position for 10 minutes closes itself, and its track is deleted an hour after it ends.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (StartMapperSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MapperSession | QuotaError]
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
    body: StartMapperSessionRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | MapperSession | QuotaError | None:
    """Start mapping coverage with a device

     Positions posted to the session are matched to the device's uplinks heard within 15 seconds of each.
    Your own open session for the device is resumed (200); someone else's is a 409. A session with no
    position for 10 minutes closes itself, and its track is deleted an hour after it ends.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (StartMapperSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MapperSession | QuotaError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

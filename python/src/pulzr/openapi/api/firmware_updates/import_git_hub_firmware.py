from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_firmware_image_response import GetFirmwareImageResponse
from ...models.import_git_hub_firmware_request import ImportGitHubFirmwareRequest
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ImportGitHubFirmwareRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/firmware/github",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetFirmwareImageResponse | QuotaError | None:
    if response.status_code == 201:
        response_201 = GetFirmwareImageResponse.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GetFirmwareImageResponse | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportGitHubFirmwareRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetFirmwareImageResponse | QuotaError]:
    """Import a release or build as an image

     Org admin. `{deviceTypeId, kind, id}` with `kind` `release` or `build` and the id the list gave.
    The image and its firmware.json are checked exactly as an upload's (409 when signed with a key
    the type does not accept, or when the same bytes are already an image). A release published in a
    linked repository is imported this way by itself.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ImportGitHubFirmwareRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetFirmwareImageResponse | QuotaError]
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
    body: ImportGitHubFirmwareRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GetFirmwareImageResponse | QuotaError | None:
    """Import a release or build as an image

     Org admin. `{deviceTypeId, kind, id}` with `kind` `release` or `build` and the id the list gave.
    The image and its firmware.json are checked exactly as an upload's (409 when signed with a key
    the type does not accept, or when the same bytes are already an image). A release published in a
    linked repository is imported this way by itself.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ImportGitHubFirmwareRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetFirmwareImageResponse | QuotaError
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportGitHubFirmwareRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetFirmwareImageResponse | QuotaError]:
    """Import a release or build as an image

     Org admin. `{deviceTypeId, kind, id}` with `kind` `release` or `build` and the id the list gave.
    The image and its firmware.json are checked exactly as an upload's (409 when signed with a key
    the type does not accept, or when the same bytes are already an image). A release published in a
    linked repository is imported this way by itself.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ImportGitHubFirmwareRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetFirmwareImageResponse | QuotaError]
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
    body: ImportGitHubFirmwareRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GetFirmwareImageResponse | QuotaError | None:
    """Import a release or build as an image

     Org admin. `{deviceTypeId, kind, id}` with `kind` `release` or `build` and the id the list gave.
    The image and its firmware.json are checked exactly as an upload's (409 when signed with a key
    the type does not accept, or when the same bytes are already an image). A release published in a
    linked repository is imported this way by itself.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ImportGitHubFirmwareRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetFirmwareImageResponse | QuotaError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

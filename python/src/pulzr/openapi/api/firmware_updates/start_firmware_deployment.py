from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.start_firmware_deployment_request import StartFirmwareDeploymentRequest
from ...models.start_firmware_deployment_response import StartFirmwareDeploymentResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    deployment_id: UUID,
    *,
    body: StartFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/firmware/deployments/{deployment_id}/start".format(
            deployment_id=quote(str(deployment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | StartFirmwareDeploymentResponse | None:
    if response.status_code == 200:
        response_200 = StartFirmwareDeploymentResponse.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | QuotaError | StartFirmwareDeploymentResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    deployment_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | StartFirmwareDeploymentResponse]:
    """Start a deployment: reflashes devices

     Org admin. `confirm` must repeat the deployment's name exactly. Sends it to the LNS and starts it;
    an LNS refusal leaves it a draft with `error`. The device type is checked again first: a draft whose
    profile has since taken another type's codec, or whose image has no type, is 409 and stays a draft.
    Emits `firmware.deployment_finished` when it ends.

    Args:
        deployment_id (UUID):  Example: 9c8b7a6d-5e4f-4a3b-9c2d-1e0f9a8b7c6d.
        x_active_org (str | Unset):  Example: usc.
        body (StartFirmwareDeploymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | StartFirmwareDeploymentResponse]
    """

    kwargs = _get_kwargs(
        deployment_id=deployment_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    deployment_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | StartFirmwareDeploymentResponse | None:
    """Start a deployment: reflashes devices

     Org admin. `confirm` must repeat the deployment's name exactly. Sends it to the LNS and starts it;
    an LNS refusal leaves it a draft with `error`. The device type is checked again first: a draft whose
    profile has since taken another type's codec, or whose image has no type, is 409 and stays a draft.
    Emits `firmware.deployment_finished` when it ends.

    Args:
        deployment_id (UUID):  Example: 9c8b7a6d-5e4f-4a3b-9c2d-1e0f9a8b7c6d.
        x_active_org (str | Unset):  Example: usc.
        body (StartFirmwareDeploymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | StartFirmwareDeploymentResponse
    """

    return sync_detailed(
        deployment_id=deployment_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    deployment_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | StartFirmwareDeploymentResponse]:
    """Start a deployment: reflashes devices

     Org admin. `confirm` must repeat the deployment's name exactly. Sends it to the LNS and starts it;
    an LNS refusal leaves it a draft with `error`. The device type is checked again first: a draft whose
    profile has since taken another type's codec, or whose image has no type, is 409 and stays a draft.
    Emits `firmware.deployment_finished` when it ends.

    Args:
        deployment_id (UUID):  Example: 9c8b7a6d-5e4f-4a3b-9c2d-1e0f9a8b7c6d.
        x_active_org (str | Unset):  Example: usc.
        body (StartFirmwareDeploymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | StartFirmwareDeploymentResponse]
    """

    kwargs = _get_kwargs(
        deployment_id=deployment_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    deployment_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | StartFirmwareDeploymentResponse | None:
    """Start a deployment: reflashes devices

     Org admin. `confirm` must repeat the deployment's name exactly. Sends it to the LNS and starts it;
    an LNS refusal leaves it a draft with `error`. The device type is checked again first: a draft whose
    profile has since taken another type's codec, or whose image has no type, is 409 and stays a draft.
    Emits `firmware.deployment_finished` when it ends.

    Args:
        deployment_id (UUID):  Example: 9c8b7a6d-5e4f-4a3b-9c2d-1e0f9a8b7c6d.
        x_active_org (str | Unset):  Example: usc.
        body (StartFirmwareDeploymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | StartFirmwareDeploymentResponse
    """

    return (
        await asyncio_detailed(
            deployment_id=deployment_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

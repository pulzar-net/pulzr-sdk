from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.plan_firmware_deployment_request import PlanFirmwareDeploymentRequest
from ...models.plan_firmware_deployment_response import PlanFirmwareDeploymentResponse
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PlanFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/firmware/plan",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | PlanFirmwareDeploymentResponse | QuotaError | None:
    if response.status_code == 200:
        response_200 = PlanFirmwareDeploymentResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | PlanFirmwareDeploymentResponse | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PlanFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | PlanFirmwareDeploymentResponse | QuotaError]:
    """What a deployment would do, and how long it would take

     Changes nothing. Takes the body of a create and answers with the devices it selects, the
    multicast and fragmentation settings, and the estimate: fragments, airtime, the spacing the LNS
    and the duty cycle force, and the bounds of the unicast setup before the session.

    Every device must be of the image's device type, by the codec last deployed into its profile:
    otherwise 409 with `differ`, how many are not, and their `devEuis` (the first 50). An image with
    no type is 409 until one is set. `deviceTypeId`, when given, must be the image's type.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (PlanFirmwareDeploymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PlanFirmwareDeploymentResponse | QuotaError]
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
    body: PlanFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | PlanFirmwareDeploymentResponse | QuotaError | None:
    """What a deployment would do, and how long it would take

     Changes nothing. Takes the body of a create and answers with the devices it selects, the
    multicast and fragmentation settings, and the estimate: fragments, airtime, the spacing the LNS
    and the duty cycle force, and the bounds of the unicast setup before the session.

    Every device must be of the image's device type, by the codec last deployed into its profile:
    otherwise 409 with `differ`, how many are not, and their `devEuis` (the first 50). An image with
    no type is 409 until one is set. `deviceTypeId`, when given, must be the image's type.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (PlanFirmwareDeploymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PlanFirmwareDeploymentResponse | QuotaError
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PlanFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | PlanFirmwareDeploymentResponse | QuotaError]:
    """What a deployment would do, and how long it would take

     Changes nothing. Takes the body of a create and answers with the devices it selects, the
    multicast and fragmentation settings, and the estimate: fragments, airtime, the spacing the LNS
    and the duty cycle force, and the bounds of the unicast setup before the session.

    Every device must be of the image's device type, by the codec last deployed into its profile:
    otherwise 409 with `differ`, how many are not, and their `devEuis` (the first 50). An image with
    no type is 409 until one is set. `deviceTypeId`, when given, must be the image's type.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (PlanFirmwareDeploymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PlanFirmwareDeploymentResponse | QuotaError]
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
    body: PlanFirmwareDeploymentRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | PlanFirmwareDeploymentResponse | QuotaError | None:
    """What a deployment would do, and how long it would take

     Changes nothing. Takes the body of a create and answers with the devices it selects, the
    multicast and fragmentation settings, and the estimate: fragments, airtime, the spacing the LNS
    and the duty cycle force, and the bounds of the unicast setup before the session.

    Every device must be of the image's device type, by the codec last deployed into its profile:
    otherwise 409 with `differ`, how many are not, and their `devEuis` (the first 50). An image with
    no type is 409 until one is set. `deviceTypeId`, when given, must be the image's type.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (PlanFirmwareDeploymentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PlanFirmwareDeploymentResponse | QuotaError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

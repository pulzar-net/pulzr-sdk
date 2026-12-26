from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.onboarding_devices import OnboardingDevices
from ...models.onboarding_dry_run import OnboardingDryRun
from ...models.onboarding_registration import OnboardingRegistration
from ...models.register_onboarding_devices_request_form_data import (
    RegisterOnboardingDevicesRequestFormData,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: UUID,
    *,
    body: OnboardingDevices | RegisterOnboardingDevicesRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/onboarding/sessions/{session_id}/devices".format(
            session_id=quote(str(session_id), safe=""),
        ),
    }

    if isinstance(body, OnboardingDevices):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RegisterOnboardingDevicesRequestFormData):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration | None:
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> OnboardingDryRun | OnboardingRegistration:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_register_onboarding_devices_response_200_type_0 = (
                    OnboardingDryRun.from_dict(data)
                )

                return componentsschemas_register_onboarding_devices_response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_register_onboarding_devices_response_200_type_1 = (
                OnboardingRegistration.from_dict(data)
            )

            return componentsschemas_register_onboarding_devices_response_200_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = OnboardingRegistration.from_dict(response.json())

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
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration
]:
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
    body: OnboardingDevices | RegisterOnboardingDevicesRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[
    Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration
]:
    """Register devices of the onboarded model

     Any of `devices`, `qr` (LoRa Alliance TR005 texts, `LW:D0:...`), `csv` (with a header naming
    DevEUI/JoinEUI/AppKey/Name columns, or without one in that order), `labelPhoto` (read by the model).
    A TR005 code carries no AppKey: send it beside the code as `{qr, appKey}`. BLE devices are `{mac,
    name}`.

    `dryRun` parses and returns the rows, keys included, and registers nothing; it works in any status.
    Otherwise the session must be `registering`, `waiting_for_uplink` or `live` (409). Each row succeeds
    or
    fails on its own: 201 when at least one registered, 200 when none did.
    The first registration moves the session to `waiting_for_uplink`.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.
        body (OnboardingDevices):
        body (RegisterOnboardingDevicesRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        body=body,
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
    body: OnboardingDevices | RegisterOnboardingDevicesRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration | None:
    """Register devices of the onboarded model

     Any of `devices`, `qr` (LoRa Alliance TR005 texts, `LW:D0:...`), `csv` (with a header naming
    DevEUI/JoinEUI/AppKey/Name columns, or without one in that order), `labelPhoto` (read by the model).
    A TR005 code carries no AppKey: send it beside the code as `{qr, appKey}`. BLE devices are `{mac,
    name}`.

    `dryRun` parses and returns the rows, keys included, and registers nothing; it works in any status.
    Otherwise the session must be `registering`, `waiting_for_uplink` or `live` (409). Each row succeeds
    or
    fails on its own: 201 when at least one registered, 200 when none did.
    The first registration moves the session to `waiting_for_uplink`.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.
        body (OnboardingDevices):
        body (RegisterOnboardingDevicesRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OnboardingDevices | RegisterOnboardingDevicesRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[
    Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration
]:
    """Register devices of the onboarded model

     Any of `devices`, `qr` (LoRa Alliance TR005 texts, `LW:D0:...`), `csv` (with a header naming
    DevEUI/JoinEUI/AppKey/Name columns, or without one in that order), `labelPhoto` (read by the model).
    A TR005 code carries no AppKey: send it beside the code as `{qr, appKey}`. BLE devices are `{mac,
    name}`.

    `dryRun` parses and returns the rows, keys included, and registers nothing; it works in any status.
    Otherwise the session must be `registering`, `waiting_for_uplink` or `live` (409). Each row succeeds
    or
    fails on its own: 201 when at least one registered, 200 when none did.
    The first registration moves the session to `waiting_for_uplink`.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.
        body (OnboardingDevices):
        body (RegisterOnboardingDevicesRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OnboardingDevices | RegisterOnboardingDevicesRequestFormData | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration | None:
    """Register devices of the onboarded model

     Any of `devices`, `qr` (LoRa Alliance TR005 texts, `LW:D0:...`), `csv` (with a header naming
    DevEUI/JoinEUI/AppKey/Name columns, or without one in that order), `labelPhoto` (read by the model).
    A TR005 code carries no AppKey: send it beside the code as `{qr, appKey}`. BLE devices are `{mac,
    name}`.

    `dryRun` parses and returns the rows, keys included, and registers nothing; it works in any status.
    Otherwise the session must be `registering`, `waiting_for_uplink` or `live` (409). Each row succeeds
    or
    fails on its own: 201 when at least one registered, 200 when none did.
    The first registration moves the session to `waiting_for_uplink`.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.
        body (OnboardingDevices):
        body (RegisterOnboardingDevicesRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OnboardingDryRun | OnboardingRegistration | OnboardingRegistration
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

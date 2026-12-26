from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_diagnosis import DeviceDiagnosis
from ...models.error import Error
from ...models.judge_device_diagnosis_request import JudgeDeviceDiagnosisRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    diagnosis_id: UUID,
    *,
    body: JudgeDeviceDiagnosisRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/devices/{dev_eui}/diagnosis/{diagnosis_id}/verdict".format(
            dev_eui=quote(str(dev_eui), safe=""),
            diagnosis_id=quote(str(diagnosis_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceDiagnosis | Error | None:
    if response.status_code == 200:
        response_200 = DeviceDiagnosis.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceDiagnosis | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dev_eui: str,
    diagnosis_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: JudgeDeviceDiagnosisRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceDiagnosis | Error]:
    """Say whether a diagnosis was right

     Right or Wrong from somebody who looked. Replaces the verdict the evidence gave when the device came
    back.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        diagnosis_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (JudgeDeviceDiagnosisRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceDiagnosis | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        diagnosis_id=diagnosis_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    diagnosis_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: JudgeDeviceDiagnosisRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceDiagnosis | Error | None:
    """Say whether a diagnosis was right

     Right or Wrong from somebody who looked. Replaces the verdict the evidence gave when the device came
    back.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        diagnosis_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (JudgeDeviceDiagnosisRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceDiagnosis | Error
    """

    return sync_detailed(
        dev_eui=dev_eui,
        diagnosis_id=diagnosis_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    diagnosis_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: JudgeDeviceDiagnosisRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceDiagnosis | Error]:
    """Say whether a diagnosis was right

     Right or Wrong from somebody who looked. Replaces the verdict the evidence gave when the device came
    back.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        diagnosis_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (JudgeDeviceDiagnosisRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceDiagnosis | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        diagnosis_id=diagnosis_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    diagnosis_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: JudgeDeviceDiagnosisRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceDiagnosis | Error | None:
    """Say whether a diagnosis was right

     Right or Wrong from somebody who looked. Replaces the verdict the evidence gave when the device came
    back.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        diagnosis_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (JudgeDeviceDiagnosisRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceDiagnosis | Error
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            diagnosis_id=diagnosis_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

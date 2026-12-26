from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_diagnoses import DeviceDiagnoses
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/devices/{dev_eui}/diagnosis".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceDiagnoses | Error | None:
    if response.status_code == 200:
        response_200 = DeviceDiagnoses.from_dict(response.json())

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
) -> Response[DeviceDiagnoses | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceDiagnoses | Error]:
    """Why a device went quiet

     The diagnosis made when the device last went offline, and the nine before it. Rules score each
    candidate cause from stored data (every gateway that heard it offline, signal falling over days,
    battery, a codec deployment, joins with no uplinks, a frame counter reset, fair use, a move) and the
    best above the threshold is `cause`, with `evidence` in numbers and times and a `fix`. When none is,
    `cause` is `unexplained` and, if the organization has a background agent watching offline devices,
    `hypothesis` is that agent's, `source` is `model`. `outcome` is `confirmed` or `refuted`, by the
    evidence when the device came back (`outcomeSource` `auto`) or by a person.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceDiagnoses | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> DeviceDiagnoses | Error | None:
    """Why a device went quiet

     The diagnosis made when the device last went offline, and the nine before it. Rules score each
    candidate cause from stored data (every gateway that heard it offline, signal falling over days,
    battery, a codec deployment, joins with no uplinks, a frame counter reset, fair use, a move) and the
    best above the threshold is `cause`, with `evidence` in numbers and times and a `fix`. When none is,
    `cause` is `unexplained` and, if the organization has a background agent watching offline devices,
    `hypothesis` is that agent's, `source` is `model`. `outcome` is `confirmed` or `refuted`, by the
    evidence when the device came back (`outcomeSource` `auto`) or by a person.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceDiagnoses | Error
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceDiagnoses | Error]:
    """Why a device went quiet

     The diagnosis made when the device last went offline, and the nine before it. Rules score each
    candidate cause from stored data (every gateway that heard it offline, signal falling over days,
    battery, a codec deployment, joins with no uplinks, a frame counter reset, fair use, a move) and the
    best above the threshold is `cause`, with `evidence` in numbers and times and a `fix`. When none is,
    `cause` is `unexplained` and, if the organization has a background agent watching offline devices,
    `hypothesis` is that agent's, `source` is `model`. `outcome` is `confirmed` or `refuted`, by the
    evidence when the device came back (`outcomeSource` `auto`) or by a person.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceDiagnoses | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> DeviceDiagnoses | Error | None:
    """Why a device went quiet

     The diagnosis made when the device last went offline, and the nine before it. Rules score each
    candidate cause from stored data (every gateway that heard it offline, signal falling over days,
    battery, a codec deployment, joins with no uplinks, a frame counter reset, fair use, a move) and the
    best above the threshold is `cause`, with `evidence` in numbers and times and a `fix`. When none is,
    `cause` is `unexplained` and, if the organization has a background agent watching offline devices,
    `hypothesis` is that agent's, `source` is `model`. `outcome` is `confirmed` or `refuted`, by the
    evidence when the device came back (`outcomeSource` `auto`) or by a person.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceDiagnoses | Error
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed

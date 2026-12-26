from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.report_community_codec_problem_request import (
    ReportCommunityCodecProblemRequest,
)
from ...models.report_community_codec_problem_response_200 import (
    ReportCommunityCodecProblemResponse200,
)
from ...models.report_community_codec_problem_response_201 import (
    ReportCommunityCodecProblemResponse201,
)
from ...types import Response


def _get_kwargs(
    device_type_id: UUID,
    *,
    body: ReportCommunityCodecProblemRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/device-types/{device_type_id}/community/report".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    Any
    | ReportCommunityCodecProblemResponse200
    | ReportCommunityCodecProblemResponse201
    | None
):
    if response.status_code == 200:
        response_200 = ReportCommunityCodecProblemResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = ReportCommunityCodecProblemResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    Any
    | ReportCommunityCodecProblemResponse200
    | ReportCommunityCodecProblemResponse201
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ReportCommunityCodecProblemRequest,
) -> Response[
    Any
    | ReportCommunityCodecProblemResponse200
    | ReportCommunityCodecProblemResponse201
]:
    """Report a problem with a community codec

     An issue on the codec author's repository under the reporter's own GitHub account, opened for them
    (201, `filed`) when their Pulzr sign-in has GitHub linked, else prepared for them to submit (200,
    `url`). An API key's report is always prepared. Values under keys that name a secret, and addresses,
    are taken out of `evidence`; the organization is never named. At most ten an hour.

    Args:
        device_type_id (UUID):
        body (ReportCommunityCodecProblemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReportCommunityCodecProblemResponse200 | ReportCommunityCodecProblemResponse201]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ReportCommunityCodecProblemRequest,
) -> (
    Any
    | ReportCommunityCodecProblemResponse200
    | ReportCommunityCodecProblemResponse201
    | None
):
    """Report a problem with a community codec

     An issue on the codec author's repository under the reporter's own GitHub account, opened for them
    (201, `filed`) when their Pulzr sign-in has GitHub linked, else prepared for them to submit (200,
    `url`). An API key's report is always prepared. Values under keys that name a secret, and addresses,
    are taken out of `evidence`; the organization is never named. At most ten an hour.

    Args:
        device_type_id (UUID):
        body (ReportCommunityCodecProblemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReportCommunityCodecProblemResponse200 | ReportCommunityCodecProblemResponse201
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ReportCommunityCodecProblemRequest,
) -> Response[
    Any
    | ReportCommunityCodecProblemResponse200
    | ReportCommunityCodecProblemResponse201
]:
    """Report a problem with a community codec

     An issue on the codec author's repository under the reporter's own GitHub account, opened for them
    (201, `filed`) when their Pulzr sign-in has GitHub linked, else prepared for them to submit (200,
    `url`). An API key's report is always prepared. Values under keys that name a secret, and addresses,
    are taken out of `evidence`; the organization is never named. At most ten an hour.

    Args:
        device_type_id (UUID):
        body (ReportCommunityCodecProblemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReportCommunityCodecProblemResponse200 | ReportCommunityCodecProblemResponse201]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ReportCommunityCodecProblemRequest,
) -> (
    Any
    | ReportCommunityCodecProblemResponse200
    | ReportCommunityCodecProblemResponse201
    | None
):
    """Report a problem with a community codec

     An issue on the codec author's repository under the reporter's own GitHub account, opened for them
    (201, `filed`) when their Pulzr sign-in has GitHub linked, else prepared for them to submit (200,
    `url`). An API key's report is always prepared. Values under keys that name a secret, and addresses,
    are taken out of `evidence`; the organization is never named. At most ten an hour.

    Args:
        device_type_id (UUID):
        body (ReportCommunityCodecProblemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReportCommunityCodecProblemResponse200 | ReportCommunityCodecProblemResponse201
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            body=body,
        )
    ).parsed

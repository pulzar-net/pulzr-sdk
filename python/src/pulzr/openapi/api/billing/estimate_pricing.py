from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.pricing_estimate import PricingEstimate
from ...models.pricing_estimate_request import PricingEstimateRequest
from ...types import Response


def _get_kwargs(
    *,
    body: PricingEstimateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/pricing/estimate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | PricingEstimate | None:
    if response.status_code == 200:
        response_200 = PricingEstimate.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | PricingEstimate]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PricingEstimateRequest,
) -> Response[Error | PricingEstimate]:
    """Estimate a deployment

     Unauthenticated. Gateways by model and count per site, SIMs, the plan that fits, the one-time
    hardware total and the monthly estimate. The monthly lines are worked out by the code that writes a
    statement, so a quote and an invoice agree. The one-time total is each gateway plus its setup fee,
    and a SIM fee per gateway at a cellular site. 503 with `code` `sizing_rule_missing`,
    `catalog_price_missing`, `no_cellular_gateway` or `catalog_unavailable` (the shop's catalog cannot
    be reached) when the sizing rules or hardware the deployment needs are not there; 422 `no_plan_fits`
    when no self-serve plan holds it. Limited per address.

    Args:
        body (PricingEstimateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PricingEstimate]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PricingEstimateRequest,
) -> Error | PricingEstimate | None:
    """Estimate a deployment

     Unauthenticated. Gateways by model and count per site, SIMs, the plan that fits, the one-time
    hardware total and the monthly estimate. The monthly lines are worked out by the code that writes a
    statement, so a quote and an invoice agree. The one-time total is each gateway plus its setup fee,
    and a SIM fee per gateway at a cellular site. 503 with `code` `sizing_rule_missing`,
    `catalog_price_missing`, `no_cellular_gateway` or `catalog_unavailable` (the shop's catalog cannot
    be reached) when the sizing rules or hardware the deployment needs are not there; 422 `no_plan_fits`
    when no self-serve plan holds it. Limited per address.

    Args:
        body (PricingEstimateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PricingEstimate
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PricingEstimateRequest,
) -> Response[Error | PricingEstimate]:
    """Estimate a deployment

     Unauthenticated. Gateways by model and count per site, SIMs, the plan that fits, the one-time
    hardware total and the monthly estimate. The monthly lines are worked out by the code that writes a
    statement, so a quote and an invoice agree. The one-time total is each gateway plus its setup fee,
    and a SIM fee per gateway at a cellular site. 503 with `code` `sizing_rule_missing`,
    `catalog_price_missing`, `no_cellular_gateway` or `catalog_unavailable` (the shop's catalog cannot
    be reached) when the sizing rules or hardware the deployment needs are not there; 422 `no_plan_fits`
    when no self-serve plan holds it. Limited per address.

    Args:
        body (PricingEstimateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PricingEstimate]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PricingEstimateRequest,
) -> Error | PricingEstimate | None:
    """Estimate a deployment

     Unauthenticated. Gateways by model and count per site, SIMs, the plan that fits, the one-time
    hardware total and the monthly estimate. The monthly lines are worked out by the code that writes a
    statement, so a quote and an invoice agree. The one-time total is each gateway plus its setup fee,
    and a SIM fee per gateway at a cellular site. 503 with `code` `sizing_rule_missing`,
    `catalog_price_missing`, `no_cellular_gateway` or `catalog_unavailable` (the shop's catalog cannot
    be reached) when the sizing rules or hardware the deployment needs are not there; 422 `no_plan_fits`
    when no self-serve plan holds it. Limited per address.

    Args:
        body (PricingEstimateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PricingEstimate
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed

from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.approval_decisions import ApprovalDecisions
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: UUID,
    *,
    body: ApprovalDecisions,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agent/runs/{run_id}/approvals".format(
            run_id=quote(str(run_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | str | None:
    if response.status_code == 200:
        response_200 = response.text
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
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApprovalDecisions,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Approve or deny a run's waiting actions

     Decide every waiting action in one call (400 otherwise). Approving a destructive one needs `confirm`
    equal to the approval's `confirm` value. The run resumes and streams exactly as
    `POST .../messages` does. Approved calls run with the approver's credential.

    For the assistant, only the conversation's owner may answer. For a background agent's proposal, any
    org admin may. An agent's own key is refused (403).

    Args:
        run_id (UUID):  Example: 9e1b3d5f-7a2c-4e6b-8d0f-2b4d6f8a0c1e.
        x_active_org (str | Unset):  Example: usc.
        body (ApprovalDecisions):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApprovalDecisions,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Approve or deny a run's waiting actions

     Decide every waiting action in one call (400 otherwise). Approving a destructive one needs `confirm`
    equal to the approval's `confirm` value. The run resumes and streams exactly as
    `POST .../messages` does. Approved calls run with the approver's credential.

    For the assistant, only the conversation's owner may answer. For a background agent's proposal, any
    org admin may. An agent's own key is refused (403).

    Args:
        run_id (UUID):  Example: 9e1b3d5f-7a2c-4e6b-8d0f-2b4d6f8a0c1e.
        x_active_org (str | Unset):  Example: usc.
        body (ApprovalDecisions):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApprovalDecisions,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Approve or deny a run's waiting actions

     Decide every waiting action in one call (400 otherwise). Approving a destructive one needs `confirm`
    equal to the approval's `confirm` value. The run resumes and streams exactly as
    `POST .../messages` does. Approved calls run with the approver's credential.

    For the assistant, only the conversation's owner may answer. For a background agent's proposal, any
    org admin may. An agent's own key is refused (403).

    Args:
        run_id (UUID):  Example: 9e1b3d5f-7a2c-4e6b-8d0f-2b4d6f8a0c1e.
        x_active_org (str | Unset):  Example: usc.
        body (ApprovalDecisions):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApprovalDecisions,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Approve or deny a run's waiting actions

     Decide every waiting action in one call (400 otherwise). Approving a destructive one needs `confirm`
    equal to the approval's `confirm` value. The run resumes and streams exactly as
    `POST .../messages` does. Approved calls run with the approver's credential.

    For the assistant, only the conversation's owner may answer. For a background agent's proposal, any
    org admin may. An agent's own key is refused (403).

    Args:
        run_id (UUID):  Example: 9e1b3d5f-7a2c-4e6b-8d0f-2b4d6f8a0c1e.
        x_active_org (str | Unset):  Example: usc.
        body (ApprovalDecisions):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed

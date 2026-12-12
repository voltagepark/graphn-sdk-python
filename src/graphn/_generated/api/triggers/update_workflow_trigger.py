from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.trigger import Trigger
from ...models.trigger_update import TriggerUpdate
from ...types import Response


def _get_kwargs(
    workspace_id: str,
    workflow_id: str,
    trigger_id: str,
    *,
    body: TriggerUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/{workspace_id}/workflows/{workflow_id}/triggers/{trigger_id}".format(
            workspace_id=quote(str(workspace_id), safe=""),
            workflow_id=quote(str(workflow_id), safe=""),
            trigger_id=quote(str(trigger_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Trigger | None:
    if response.status_code == 200:
        response_200 = Trigger.from_dict(response.json())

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
) -> Response[Error | Trigger]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    workflow_id: str,
    trigger_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: TriggerUpdate,
) -> Response[Error | Trigger]:
    """Update a nested trigger

    Args:
        workspace_id (str):
        workflow_id (str):
        trigger_id (str):
        body (TriggerUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Trigger]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        workflow_id=workflow_id,
        trigger_id=trigger_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    workflow_id: str,
    trigger_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: TriggerUpdate,
) -> Error | Trigger | None:
    """Update a nested trigger

    Args:
        workspace_id (str):
        workflow_id (str):
        trigger_id (str):
        body (TriggerUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Trigger
    """

    return sync_detailed(
        workspace_id=workspace_id,
        workflow_id=workflow_id,
        trigger_id=trigger_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    workflow_id: str,
    trigger_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: TriggerUpdate,
) -> Response[Error | Trigger]:
    """Update a nested trigger

    Args:
        workspace_id (str):
        workflow_id (str):
        trigger_id (str):
        body (TriggerUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Trigger]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        workflow_id=workflow_id,
        trigger_id=trigger_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    workflow_id: str,
    trigger_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: TriggerUpdate,
) -> Error | Trigger | None:
    """Update a nested trigger

    Args:
        workspace_id (str):
        workflow_id (str):
        trigger_id (str):
        body (TriggerUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Trigger
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            workflow_id=workflow_id,
            trigger_id=trigger_id,
            client=client,
            body=body,
        )
    ).parsed

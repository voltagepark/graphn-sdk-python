from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.spend_limit import SpendLimit
from ...models.spend_limit_upsert import SpendLimitUpsert
from ...types import Response


def _get_kwargs(
    org_id: str,
    workspace_id: str,
    *,
    body: SpendLimitUpsert,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/{org_id}/billing/spend-limits/workspaces/{workspace_id}".format(
            org_id=quote(str(org_id), safe=""),
            workspace_id=quote(str(workspace_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SpendLimit | None:
    if response.status_code == 200:
        response_200 = SpendLimit.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
) -> Response[Error | SpendLimit]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: str,
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SpendLimitUpsert,
) -> Response[Error | SpendLimit]:
    """Configure a workspace monetary spend limit

    Args:
        org_id (str):
        workspace_id (str):
        body (SpendLimitUpsert):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SpendLimit]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        workspace_id=workspace_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: str,
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SpendLimitUpsert,
) -> Error | SpendLimit | None:
    """Configure a workspace monetary spend limit

    Args:
        org_id (str):
        workspace_id (str):
        body (SpendLimitUpsert):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SpendLimit
    """

    return sync_detailed(
        org_id=org_id,
        workspace_id=workspace_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: str,
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SpendLimitUpsert,
) -> Response[Error | SpendLimit]:
    """Configure a workspace monetary spend limit

    Args:
        org_id (str):
        workspace_id (str):
        body (SpendLimitUpsert):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SpendLimit]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        workspace_id=workspace_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: str,
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SpendLimitUpsert,
) -> Error | SpendLimit | None:
    """Configure a workspace monetary spend limit

    Args:
        org_id (str):
        workspace_id (str):
        body (SpendLimitUpsert):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SpendLimit
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            workspace_id=workspace_id,
            client=client,
            body=body,
        )
    ).parsed

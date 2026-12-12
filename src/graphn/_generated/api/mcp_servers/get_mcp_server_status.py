from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.mcp_server_status import McpServerStatus
from ...types import Response


def _get_kwargs(
    workspace_id: str,
    server_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{workspace_id}/mcp-servers/{server_id}/status".format(
            workspace_id=quote(str(workspace_id), safe=""),
            server_id=quote(str(server_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | McpServerStatus | None:
    if response.status_code == 200:
        response_200 = McpServerStatus.from_dict(response.json())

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
) -> Response[Error | McpServerStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    server_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | McpServerStatus]:
    """Get MCP server runtime status

    Args:
        workspace_id (str):
        server_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | McpServerStatus]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        server_id=server_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    server_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | McpServerStatus | None:
    """Get MCP server runtime status

    Args:
        workspace_id (str):
        server_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | McpServerStatus
    """

    return sync_detailed(
        workspace_id=workspace_id,
        server_id=server_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    server_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | McpServerStatus]:
    """Get MCP server runtime status

    Args:
        workspace_id (str):
        server_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | McpServerStatus]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        server_id=server_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    server_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | McpServerStatus | None:
    """Get MCP server runtime status

    Args:
        workspace_id (str):
        server_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | McpServerStatus
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            server_id=server_id,
            client=client,
        )
    ).parsed

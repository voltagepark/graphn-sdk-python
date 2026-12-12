from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.tool_test_request import ToolTestRequest
from ...models.tool_test_response import ToolTestResponse
from ...types import Response


def _get_kwargs(
    workspace_id: str,
    server_id: str,
    tool_name: str,
    *,
    body: ToolTestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{workspace_id}/mcp-servers/{server_id}/tools/{tool_name}/test".format(
            workspace_id=quote(str(workspace_id), safe=""),
            server_id=quote(str(server_id), safe=""),
            tool_name=quote(str(tool_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ToolTestResponse | None:
    if response.status_code == 200:
        response_200 = ToolTestResponse.from_dict(response.json())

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
) -> Response[Error | ToolTestResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    server_id: str,
    tool_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ToolTestRequest,
) -> Response[Error | ToolTestResponse]:
    """Test an MCP tool

    Args:
        workspace_id (str):
        server_id (str):
        tool_name (str):
        body (ToolTestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ToolTestResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        server_id=server_id,
        tool_name=tool_name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    server_id: str,
    tool_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ToolTestRequest,
) -> Error | ToolTestResponse | None:
    """Test an MCP tool

    Args:
        workspace_id (str):
        server_id (str):
        tool_name (str):
        body (ToolTestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ToolTestResponse
    """

    return sync_detailed(
        workspace_id=workspace_id,
        server_id=server_id,
        tool_name=tool_name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    server_id: str,
    tool_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ToolTestRequest,
) -> Response[Error | ToolTestResponse]:
    """Test an MCP tool

    Args:
        workspace_id (str):
        server_id (str):
        tool_name (str):
        body (ToolTestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ToolTestResponse]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        server_id=server_id,
        tool_name=tool_name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    server_id: str,
    tool_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ToolTestRequest,
) -> Error | ToolTestResponse | None:
    """Test an MCP tool

    Args:
        workspace_id (str):
        server_id (str):
        tool_name (str):
        body (ToolTestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ToolTestResponse
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            server_id=server_id,
            tool_name=tool_name,
            client=client,
            body=body,
        )
    ).parsed

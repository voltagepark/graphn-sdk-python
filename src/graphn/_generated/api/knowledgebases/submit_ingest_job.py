from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.ingest_job import IngestJob
from ...models.submit_ingest_job_request import SubmitIngestJobRequest
from ...types import Response


def _get_kwargs(
    workspace_id: str,
    kb_id: str,
    *,
    body: SubmitIngestJobRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{workspace_id}/knowledgebases/{kb_id}/ingest".format(
            workspace_id=quote(str(workspace_id), safe=""),
            kb_id=quote(str(kb_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | IngestJob | None:
    if response.status_code == 200:
        response_200 = IngestJob.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = IngestJob.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | IngestJob]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    kb_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitIngestJobRequest,
) -> Response[Error | IngestJob]:
    """Submit an async URL-ingest job

    Args:
        workspace_id (str):
        kb_id (str):
        body (SubmitIngestJobRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IngestJob]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        kb_id=kb_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    kb_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitIngestJobRequest,
) -> Error | IngestJob | None:
    """Submit an async URL-ingest job

    Args:
        workspace_id (str):
        kb_id (str):
        body (SubmitIngestJobRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IngestJob
    """

    return sync_detailed(
        workspace_id=workspace_id,
        kb_id=kb_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    kb_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitIngestJobRequest,
) -> Response[Error | IngestJob]:
    """Submit an async URL-ingest job

    Args:
        workspace_id (str):
        kb_id (str):
        body (SubmitIngestJobRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IngestJob]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        kb_id=kb_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    kb_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitIngestJobRequest,
) -> Error | IngestJob | None:
    """Submit an async URL-ingest job

    Args:
        workspace_id (str):
        kb_id (str):
        body (SubmitIngestJobRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IngestJob
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            kb_id=kb_id,
            client=client,
            body=body,
        )
    ).parsed

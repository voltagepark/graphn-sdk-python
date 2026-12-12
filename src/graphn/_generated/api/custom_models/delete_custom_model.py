from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    workspace_id: str,
    model_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/{workspace_id}/custom-models/{model_id}".format(
            workspace_id=quote(str(workspace_id), safe=""),
            model_id=quote(str(model_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    model_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a custom model

     Tears down the deployment and removes the model record. Idempotent.
    A shared LoRA base with adapters attached is refused with
    `409 HAS_ADAPTERS`.

    Deleting an adapter starts its removal from the base: it reads
    `deleting` until the base has unloaded it, and repeating the call
    returns `204`. An adapter an inference router lists is refused with
    `409 CUSTOM_MODEL_IN_USE`.

    Args:
        workspace_id (str):
        model_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        model_id=model_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    model_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a custom model

     Tears down the deployment and removes the model record. Idempotent.
    A shared LoRA base with adapters attached is refused with
    `409 HAS_ADAPTERS`.

    Deleting an adapter starts its removal from the base: it reads
    `deleting` until the base has unloaded it, and repeating the call
    returns `204`. An adapter an inference router lists is refused with
    `409 CUSTOM_MODEL_IN_USE`.

    Args:
        workspace_id (str):
        model_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        workspace_id=workspace_id,
        model_id=model_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    model_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a custom model

     Tears down the deployment and removes the model record. Idempotent.
    A shared LoRA base with adapters attached is refused with
    `409 HAS_ADAPTERS`.

    Deleting an adapter starts its removal from the base: it reads
    `deleting` until the base has unloaded it, and repeating the call
    returns `204`. An adapter an inference router lists is refused with
    `409 CUSTOM_MODEL_IN_USE`.

    Args:
        workspace_id (str):
        model_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        model_id=model_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    model_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a custom model

     Tears down the deployment and removes the model record. Idempotent.
    A shared LoRA base with adapters attached is refused with
    `409 HAS_ADAPTERS`.

    Deleting an adapter starts its removal from the base: it reads
    `deleting` until the base has unloaded it, and repeating the call
    returns `204`. An adapter an inference router lists is refused with
    `409 CUSTOM_MODEL_IN_USE`.

    Args:
        workspace_id (str):
        model_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            model_id=model_id,
            client=client,
        )
    ).parsed

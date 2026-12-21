from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.rollback_player_out import RollbackPlayerOut
from ...models.rollback_status_out import RollbackStatusOut
from ...types import UNSET, Response, Unset


def _get_kwargs(
    year: int,
    thorny_id: int,
    *,
    queue: bool | Unset = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["queue"] = queue

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/guilds/me/rollback/{year}/users/{thorny_id}".format(
            year=quote(str(year), safe=""),
            thorny_id=quote(str(thorny_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | RollbackPlayerOut | RollbackStatusOut | None:
    if response.status_code == 200:
        response_200 = RollbackPlayerOut.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = RollbackStatusOut.from_dict(response.json())

        return response_202

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | RollbackPlayerOut | RollbackStatusOut]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    year: int,
    thorny_id: int,
    *,
    client: AuthenticatedClient,
    queue: bool | Unset = True,
) -> Response[HTTPValidationError | RollbackPlayerOut | RollbackStatusOut]:
    """Get Player Rollback

     The player's Rollback for the year. If it is missing, out of date or failed, it is
    queued for computing and this returns `202` with its status instead.

    With `queue=false` nothing is queued: the last finished Rollback is returned even if it
    is out of date, or `404` if there is none. Use this for public pages.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):
        queue (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RollbackPlayerOut | RollbackStatusOut]
    """

    kwargs = _get_kwargs(
        year=year,
        thorny_id=thorny_id,
        queue=queue,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    year: int,
    thorny_id: int,
    *,
    client: AuthenticatedClient,
    queue: bool | Unset = True,
) -> HTTPValidationError | RollbackPlayerOut | RollbackStatusOut | None:
    """Get Player Rollback

     The player's Rollback for the year. If it is missing, out of date or failed, it is
    queued for computing and this returns `202` with its status instead.

    With `queue=false` nothing is queued: the last finished Rollback is returned even if it
    is out of date, or `404` if there is none. Use this for public pages.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):
        queue (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RollbackPlayerOut | RollbackStatusOut
    """

    return sync_detailed(
        year=year,
        thorny_id=thorny_id,
        client=client,
        queue=queue,
    ).parsed


async def asyncio_detailed(
    year: int,
    thorny_id: int,
    *,
    client: AuthenticatedClient,
    queue: bool | Unset = True,
) -> Response[HTTPValidationError | RollbackPlayerOut | RollbackStatusOut]:
    """Get Player Rollback

     The player's Rollback for the year. If it is missing, out of date or failed, it is
    queued for computing and this returns `202` with its status instead.

    With `queue=false` nothing is queued: the last finished Rollback is returned even if it
    is out of date, or `404` if there is none. Use this for public pages.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):
        queue (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RollbackPlayerOut | RollbackStatusOut]
    """

    kwargs = _get_kwargs(
        year=year,
        thorny_id=thorny_id,
        queue=queue,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    year: int,
    thorny_id: int,
    *,
    client: AuthenticatedClient,
    queue: bool | Unset = True,
) -> HTTPValidationError | RollbackPlayerOut | RollbackStatusOut | None:
    """Get Player Rollback

     The player's Rollback for the year. If it is missing, out of date or failed, it is
    queued for computing and this returns `202` with its status instead.

    With `queue=false` nothing is queued: the last finished Rollback is returned even if it
    is out of date, or `404` if there is none. Use this for public pages.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):
        queue (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RollbackPlayerOut | RollbackStatusOut
    """

    return (
        await asyncio_detailed(
            year=year,
            thorny_id=thorny_id,
            client=client,
            queue=queue,
        )
    ).parsed

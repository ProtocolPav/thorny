from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.rollback_server_out import RollbackServerOut
from ...models.rollback_status_out import RollbackStatusOut
from ...types import Response


def _get_kwargs(
    year: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/guilds/me/rollback/{year}".format(
            year=quote(str(year), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | RollbackServerOut | RollbackStatusOut | None:
    if response.status_code == 200:
        response_200 = RollbackServerOut.from_dict(response.json())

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
) -> Response[HTTPValidationError | RollbackServerOut | RollbackStatusOut]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    year: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | RollbackServerOut | RollbackStatusOut]:
    """Get Server Rollback

     The server's year: totals, the busiest day, the top cause of death, how many players
    won each title, and the hall of players who have finished their Rollback.

    The baseline behind it is computed in the background, normally before anyone asks.
    If it is missing or out of date, this returns `202` with its status instead.

    Args:
        year (int): The year of the Rollback

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RollbackServerOut | RollbackStatusOut]
    """

    kwargs = _get_kwargs(
        year=year,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    year: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | RollbackServerOut | RollbackStatusOut | None:
    """Get Server Rollback

     The server's year: totals, the busiest day, the top cause of death, how many players
    won each title, and the hall of players who have finished their Rollback.

    The baseline behind it is computed in the background, normally before anyone asks.
    If it is missing or out of date, this returns `202` with its status instead.

    Args:
        year (int): The year of the Rollback

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RollbackServerOut | RollbackStatusOut
    """

    return sync_detailed(
        year=year,
        client=client,
    ).parsed


async def asyncio_detailed(
    year: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | RollbackServerOut | RollbackStatusOut]:
    """Get Server Rollback

     The server's year: totals, the busiest day, the top cause of death, how many players
    won each title, and the hall of players who have finished their Rollback.

    The baseline behind it is computed in the background, normally before anyone asks.
    If it is missing or out of date, this returns `202` with its status instead.

    Args:
        year (int): The year of the Rollback

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RollbackServerOut | RollbackStatusOut]
    """

    kwargs = _get_kwargs(
        year=year,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    year: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | RollbackServerOut | RollbackStatusOut | None:
    """Get Server Rollback

     The server's year: totals, the busiest day, the top cause of death, how many players
    won each title, and the hall of players who have finished their Rollback.

    The baseline behind it is computed in the background, normally before anyone asks.
    If it is missing or out of date, this returns `202` with its status instead.

    Args:
        year (int): The year of the Rollback

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RollbackServerOut | RollbackStatusOut
    """

    return (
        await asyncio_detailed(
            year=year,
            client=client,
        )
    ).parsed

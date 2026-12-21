from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.rollback_status_out import RollbackStatusOut
from ...types import Response


def _get_kwargs(
    year: int,
    thorny_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/guilds/me/rollback/{year}/users/{thorny_id}/compute".format(
            year=quote(str(year), safe=""),
            thorny_id=quote(str(thorny_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | RollbackStatusOut | None:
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
) -> Response[HTTPValidationError | RollbackStatusOut]:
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
) -> Response[HTTPValidationError | RollbackStatusOut]:
    """Compute Player Rollback

     Starts computing the player's Rollback ahead of time, e.g. as soon as they land on the
    website. Only queues it if it is missing, out of date or failed, so it is safe to call often.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RollbackStatusOut]
    """

    kwargs = _get_kwargs(
        year=year,
        thorny_id=thorny_id,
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
) -> HTTPValidationError | RollbackStatusOut | None:
    """Compute Player Rollback

     Starts computing the player's Rollback ahead of time, e.g. as soon as they land on the
    website. Only queues it if it is missing, out of date or failed, so it is safe to call often.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RollbackStatusOut
    """

    return sync_detailed(
        year=year,
        thorny_id=thorny_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    year: int,
    thorny_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | RollbackStatusOut]:
    """Compute Player Rollback

     Starts computing the player's Rollback ahead of time, e.g. as soon as they land on the
    website. Only queues it if it is missing, out of date or failed, so it is safe to call often.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RollbackStatusOut]
    """

    kwargs = _get_kwargs(
        year=year,
        thorny_id=thorny_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    year: int,
    thorny_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | RollbackStatusOut | None:
    """Compute Player Rollback

     Starts computing the player's Rollback ahead of time, e.g. as soon as they land on the
    website. Only queues it if it is missing, out of date or failed, so it is safe to call often.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RollbackStatusOut
    """

    return (
        await asyncio_detailed(
            year=year,
            thorny_id=thorny_id,
            client=client,
        )
    ).parsed

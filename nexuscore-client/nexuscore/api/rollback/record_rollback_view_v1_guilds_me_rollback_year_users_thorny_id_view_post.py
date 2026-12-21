from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.rollback_view_out import RollbackViewOut
from ...models.view_in import ViewIn
from ...types import Response


def _get_kwargs(
    year: int,
    thorny_id: int,
    *,
    body: ViewIn,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/guilds/me/rollback/{year}/users/{thorny_id}/view".format(
            year=quote(str(year), safe=""),
            thorny_id=quote(str(thorny_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | RollbackViewOut | None:
    if response.status_code == 200:
        response_200 = RollbackViewOut.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | RollbackViewOut]:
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
    body: ViewIn,
) -> Response[HTTPValidationError | RollbackViewOut]:
    """Record Rollback View

     Records when the player first opened, completed or shared their Rollback.
    Each time is only set once; later events of the same kind keep the first time.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):
        body (ViewIn):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RollbackViewOut]
    """

    kwargs = _get_kwargs(
        year=year,
        thorny_id=thorny_id,
        body=body,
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
    body: ViewIn,
) -> HTTPValidationError | RollbackViewOut | None:
    """Record Rollback View

     Records when the player first opened, completed or shared their Rollback.
    Each time is only set once; later events of the same kind keep the first time.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):
        body (ViewIn):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RollbackViewOut
    """

    return sync_detailed(
        year=year,
        thorny_id=thorny_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    year: int,
    thorny_id: int,
    *,
    client: AuthenticatedClient,
    body: ViewIn,
) -> Response[HTTPValidationError | RollbackViewOut]:
    """Record Rollback View

     Records when the player first opened, completed or shared their Rollback.
    Each time is only set once; later events of the same kind keep the first time.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):
        body (ViewIn):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RollbackViewOut]
    """

    kwargs = _get_kwargs(
        year=year,
        thorny_id=thorny_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    year: int,
    thorny_id: int,
    *,
    client: AuthenticatedClient,
    body: ViewIn,
) -> HTTPValidationError | RollbackViewOut | None:
    """Record Rollback View

     Records when the player first opened, completed or shared their Rollback.
    Each time is only set once; later events of the same kind keep the first time.

    Args:
        year (int): The year of the Rollback
        thorny_id (int):
        body (ViewIn):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RollbackViewOut
    """

    return (
        await asyncio_detailed(
            year=year,
            thorny_id=thorny_id,
            client=client,
            body=body,
        )
    ).parsed

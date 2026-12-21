import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.paginated_list_user_out import PaginatedListUserOut
from ...models.sort_order import SortOrder
from ...models.user_sort_by import UserSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 25,
    cursor: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    thorny_ids: list[int] | None | Unset = UNSET,
    user_ids: list[int | str] | None | Unset = UNSET,
    gamertags: list[str] | None | Unset = UNSET,
    xuids: list[str] | None | Unset = UNSET,
    active: bool | None | Unset = True,
    patron: bool | None | Unset = UNSET,
    roles: list[str] | None | Unset = UNSET,
    whitelisted: bool | None | Unset = UNSET,
    has_gamertag: bool | None | Unset = UNSET,
    hidden: bool | None | Unset = UNSET,
    has_birthday: bool | None | Unset = UNSET,
    birthday_month: int | None | Unset = UNSET,
    birthday_upcoming_days: int | None | Unset = UNSET,
    joined_after: datetime.date | None | Unset = UNSET,
    joined_before: datetime.date | None | Unset = UNSET,
    last_message_after: datetime.datetime | None | Unset = UNSET,
    last_message_before: datetime.datetime | None | Unset = UNSET,
    level_min: int | None | Unset = UNSET,
    level_max: int | None | Unset = UNSET,
    balance_min: int | None | Unset = UNSET,
    balance_max: int | None | Unset = UNSET,
    dimensions: list[str] | None | Unset = UNSET,
    sort_by: UserSortBy | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    json_thorny_ids: list[int] | None | Unset
    if isinstance(thorny_ids, Unset):
        json_thorny_ids = UNSET
    elif isinstance(thorny_ids, list):
        json_thorny_ids = thorny_ids

    else:
        json_thorny_ids = thorny_ids
    params["thorny_ids"] = json_thorny_ids

    json_user_ids: list[int | str] | None | Unset
    if isinstance(user_ids, Unset):
        json_user_ids = UNSET
    elif isinstance(user_ids, list):
        json_user_ids = []
        for user_ids_type_0_item_data in user_ids:
            user_ids_type_0_item: int | str
            user_ids_type_0_item = user_ids_type_0_item_data
            json_user_ids.append(user_ids_type_0_item)

    else:
        json_user_ids = user_ids
    params["user_ids"] = json_user_ids

    json_gamertags: list[str] | None | Unset
    if isinstance(gamertags, Unset):
        json_gamertags = UNSET
    elif isinstance(gamertags, list):
        json_gamertags = gamertags

    else:
        json_gamertags = gamertags
    params["gamertags"] = json_gamertags

    json_xuids: list[str] | None | Unset
    if isinstance(xuids, Unset):
        json_xuids = UNSET
    elif isinstance(xuids, list):
        json_xuids = xuids

    else:
        json_xuids = xuids
    params["xuids"] = json_xuids

    json_active: bool | None | Unset
    if isinstance(active, Unset):
        json_active = UNSET
    else:
        json_active = active
    params["active"] = json_active

    json_patron: bool | None | Unset
    if isinstance(patron, Unset):
        json_patron = UNSET
    else:
        json_patron = patron
    params["patron"] = json_patron

    json_roles: list[str] | None | Unset
    if isinstance(roles, Unset):
        json_roles = UNSET
    elif isinstance(roles, list):
        json_roles = roles

    else:
        json_roles = roles
    params["roles"] = json_roles

    json_whitelisted: bool | None | Unset
    if isinstance(whitelisted, Unset):
        json_whitelisted = UNSET
    else:
        json_whitelisted = whitelisted
    params["whitelisted"] = json_whitelisted

    json_has_gamertag: bool | None | Unset
    if isinstance(has_gamertag, Unset):
        json_has_gamertag = UNSET
    else:
        json_has_gamertag = has_gamertag
    params["has_gamertag"] = json_has_gamertag

    json_hidden: bool | None | Unset
    if isinstance(hidden, Unset):
        json_hidden = UNSET
    else:
        json_hidden = hidden
    params["hidden"] = json_hidden

    json_has_birthday: bool | None | Unset
    if isinstance(has_birthday, Unset):
        json_has_birthday = UNSET
    else:
        json_has_birthday = has_birthday
    params["has_birthday"] = json_has_birthday

    json_birthday_month: int | None | Unset
    if isinstance(birthday_month, Unset):
        json_birthday_month = UNSET
    else:
        json_birthday_month = birthday_month
    params["birthday_month"] = json_birthday_month

    json_birthday_upcoming_days: int | None | Unset
    if isinstance(birthday_upcoming_days, Unset):
        json_birthday_upcoming_days = UNSET
    else:
        json_birthday_upcoming_days = birthday_upcoming_days
    params["birthday_upcoming_days"] = json_birthday_upcoming_days

    json_joined_after: None | str | Unset
    if isinstance(joined_after, Unset):
        json_joined_after = UNSET
    elif isinstance(joined_after, datetime.date):
        json_joined_after = joined_after.isoformat()
    else:
        json_joined_after = joined_after
    params["joined_after"] = json_joined_after

    json_joined_before: None | str | Unset
    if isinstance(joined_before, Unset):
        json_joined_before = UNSET
    elif isinstance(joined_before, datetime.date):
        json_joined_before = joined_before.isoformat()
    else:
        json_joined_before = joined_before
    params["joined_before"] = json_joined_before

    json_last_message_after: None | str | Unset
    if isinstance(last_message_after, Unset):
        json_last_message_after = UNSET
    elif isinstance(last_message_after, datetime.datetime):
        json_last_message_after = last_message_after.isoformat()
    else:
        json_last_message_after = last_message_after
    params["last_message_after"] = json_last_message_after

    json_last_message_before: None | str | Unset
    if isinstance(last_message_before, Unset):
        json_last_message_before = UNSET
    elif isinstance(last_message_before, datetime.datetime):
        json_last_message_before = last_message_before.isoformat()
    else:
        json_last_message_before = last_message_before
    params["last_message_before"] = json_last_message_before

    json_level_min: int | None | Unset
    if isinstance(level_min, Unset):
        json_level_min = UNSET
    else:
        json_level_min = level_min
    params["level_min"] = json_level_min

    json_level_max: int | None | Unset
    if isinstance(level_max, Unset):
        json_level_max = UNSET
    else:
        json_level_max = level_max
    params["level_max"] = json_level_max

    json_balance_min: int | None | Unset
    if isinstance(balance_min, Unset):
        json_balance_min = UNSET
    else:
        json_balance_min = balance_min
    params["balance_min"] = json_balance_min

    json_balance_max: int | None | Unset
    if isinstance(balance_max, Unset):
        json_balance_max = UNSET
    else:
        json_balance_max = balance_max
    params["balance_max"] = json_balance_max

    json_dimensions: list[str] | None | Unset
    if isinstance(dimensions, Unset):
        json_dimensions = UNSET
    elif isinstance(dimensions, list):
        json_dimensions = dimensions

    else:
        json_dimensions = dimensions
    params["dimensions"] = json_dimensions

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    json_sort_order: str | Unset = UNSET
    if not isinstance(sort_order, Unset):
        json_sort_order = sort_order.value

    params["sort_order"] = json_sort_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/guilds/me/users",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PaginatedListUserOut | None:
    if response.status_code == 200:
        response_200 = PaginatedListUserOut.from_dict(response.json())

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
) -> Response[HTTPValidationError | PaginatedListUserOut]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 25,
    cursor: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    thorny_ids: list[int] | None | Unset = UNSET,
    user_ids: list[int | str] | None | Unset = UNSET,
    gamertags: list[str] | None | Unset = UNSET,
    xuids: list[str] | None | Unset = UNSET,
    active: bool | None | Unset = True,
    patron: bool | None | Unset = UNSET,
    roles: list[str] | None | Unset = UNSET,
    whitelisted: bool | None | Unset = UNSET,
    has_gamertag: bool | None | Unset = UNSET,
    hidden: bool | None | Unset = UNSET,
    has_birthday: bool | None | Unset = UNSET,
    birthday_month: int | None | Unset = UNSET,
    birthday_upcoming_days: int | None | Unset = UNSET,
    joined_after: datetime.date | None | Unset = UNSET,
    joined_before: datetime.date | None | Unset = UNSET,
    last_message_after: datetime.datetime | None | Unset = UNSET,
    last_message_before: datetime.datetime | None | Unset = UNSET,
    level_min: int | None | Unset = UNSET,
    level_max: int | None | Unset = UNSET,
    balance_min: int | None | Unset = UNSET,
    balance_max: int | None | Unset = UNSET,
    dimensions: list[str] | None | Unset = UNSET,
    sort_by: UserSortBy | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
) -> Response[HTTPValidationError | PaginatedListUserOut]:
    """List Users

     Lists the guild's users, filtered and sorted, a page at a time.

    All filters are optional and combine with AND. List filters match any of
    their values; pass a list filter more than once, e.g. `thorny_ids=1&thorny_ids=2`.
    Only users still in the guild are returned unless `active=false`.

    Pass `next_cursor` from a response as `cursor` to get the next page.
    A cursor only works with the same filters and sorting it was made with.

    Args:
        limit (int | Unset): How many items to return. Default 25, max 100 Default: 25.
        cursor (None | str | Unset): The `next_cursor` from the previous page. Leave out for the
            first page
        search (None | str | Unset): Case-insensitive partial match on username, gamertag and
            whitelist
        thorny_ids (list[int] | None | Unset): Only these ThornyIDs
        user_ids (list[int | str] | None | Unset): Only these Discord user IDs
        gamertags (list[str] | None | Unset): Exact gamertag match, ignoring case
        xuids (list[str] | None | Unset): Only these XUIDs
        active (bool | None | Unset): In the guild or not. Defaults to true; pass false for users
            who left Default: True.
        patron (bool | None | Unset): Patrons only, or non-patrons only
        roles (list[str] | None | Unset): Only these roles
        whitelisted (bool | None | Unset): Has a whitelisted gamertag
        has_gamertag (bool | None | Unset): Has a linked gamertag
        hidden (bool | None | Unset): Hidden on the Live Map
        has_birthday (bool | None | Unset): Has a birthday set
        birthday_month (int | None | Unset): Birthday falls in this month (1-12)
        birthday_upcoming_days (int | None | Unset): Birthday falls within the next N days, today
            included
        joined_after (datetime.date | None | Unset): Joined on or after this date
        joined_before (datetime.date | None | Unset): Joined on or before this date
        last_message_after (datetime.datetime | None | Unset): Last gained XP at or after this
            time
        last_message_before (datetime.datetime | None | Unset): Last gained XP at or before this
            time
        level_min (int | None | Unset): Level at least
        level_max (int | None | Unset): Level at most
        balance_min (int | None | Unset): Balance at least
        balance_max (int | None | Unset): Balance at most
        dimensions (list[str] | None | Unset): Last known dimension
        sort_by (UserSortBy | Unset):
        sort_order (SortOrder | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PaginatedListUserOut]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        search=search,
        thorny_ids=thorny_ids,
        user_ids=user_ids,
        gamertags=gamertags,
        xuids=xuids,
        active=active,
        patron=patron,
        roles=roles,
        whitelisted=whitelisted,
        has_gamertag=has_gamertag,
        hidden=hidden,
        has_birthday=has_birthday,
        birthday_month=birthday_month,
        birthday_upcoming_days=birthday_upcoming_days,
        joined_after=joined_after,
        joined_before=joined_before,
        last_message_after=last_message_after,
        last_message_before=last_message_before,
        level_min=level_min,
        level_max=level_max,
        balance_min=balance_min,
        balance_max=balance_max,
        dimensions=dimensions,
        sort_by=sort_by,
        sort_order=sort_order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 25,
    cursor: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    thorny_ids: list[int] | None | Unset = UNSET,
    user_ids: list[int | str] | None | Unset = UNSET,
    gamertags: list[str] | None | Unset = UNSET,
    xuids: list[str] | None | Unset = UNSET,
    active: bool | None | Unset = True,
    patron: bool | None | Unset = UNSET,
    roles: list[str] | None | Unset = UNSET,
    whitelisted: bool | None | Unset = UNSET,
    has_gamertag: bool | None | Unset = UNSET,
    hidden: bool | None | Unset = UNSET,
    has_birthday: bool | None | Unset = UNSET,
    birthday_month: int | None | Unset = UNSET,
    birthday_upcoming_days: int | None | Unset = UNSET,
    joined_after: datetime.date | None | Unset = UNSET,
    joined_before: datetime.date | None | Unset = UNSET,
    last_message_after: datetime.datetime | None | Unset = UNSET,
    last_message_before: datetime.datetime | None | Unset = UNSET,
    level_min: int | None | Unset = UNSET,
    level_max: int | None | Unset = UNSET,
    balance_min: int | None | Unset = UNSET,
    balance_max: int | None | Unset = UNSET,
    dimensions: list[str] | None | Unset = UNSET,
    sort_by: UserSortBy | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
) -> HTTPValidationError | PaginatedListUserOut | None:
    """List Users

     Lists the guild's users, filtered and sorted, a page at a time.

    All filters are optional and combine with AND. List filters match any of
    their values; pass a list filter more than once, e.g. `thorny_ids=1&thorny_ids=2`.
    Only users still in the guild are returned unless `active=false`.

    Pass `next_cursor` from a response as `cursor` to get the next page.
    A cursor only works with the same filters and sorting it was made with.

    Args:
        limit (int | Unset): How many items to return. Default 25, max 100 Default: 25.
        cursor (None | str | Unset): The `next_cursor` from the previous page. Leave out for the
            first page
        search (None | str | Unset): Case-insensitive partial match on username, gamertag and
            whitelist
        thorny_ids (list[int] | None | Unset): Only these ThornyIDs
        user_ids (list[int | str] | None | Unset): Only these Discord user IDs
        gamertags (list[str] | None | Unset): Exact gamertag match, ignoring case
        xuids (list[str] | None | Unset): Only these XUIDs
        active (bool | None | Unset): In the guild or not. Defaults to true; pass false for users
            who left Default: True.
        patron (bool | None | Unset): Patrons only, or non-patrons only
        roles (list[str] | None | Unset): Only these roles
        whitelisted (bool | None | Unset): Has a whitelisted gamertag
        has_gamertag (bool | None | Unset): Has a linked gamertag
        hidden (bool | None | Unset): Hidden on the Live Map
        has_birthday (bool | None | Unset): Has a birthday set
        birthday_month (int | None | Unset): Birthday falls in this month (1-12)
        birthday_upcoming_days (int | None | Unset): Birthday falls within the next N days, today
            included
        joined_after (datetime.date | None | Unset): Joined on or after this date
        joined_before (datetime.date | None | Unset): Joined on or before this date
        last_message_after (datetime.datetime | None | Unset): Last gained XP at or after this
            time
        last_message_before (datetime.datetime | None | Unset): Last gained XP at or before this
            time
        level_min (int | None | Unset): Level at least
        level_max (int | None | Unset): Level at most
        balance_min (int | None | Unset): Balance at least
        balance_max (int | None | Unset): Balance at most
        dimensions (list[str] | None | Unset): Last known dimension
        sort_by (UserSortBy | Unset):
        sort_order (SortOrder | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PaginatedListUserOut
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
        search=search,
        thorny_ids=thorny_ids,
        user_ids=user_ids,
        gamertags=gamertags,
        xuids=xuids,
        active=active,
        patron=patron,
        roles=roles,
        whitelisted=whitelisted,
        has_gamertag=has_gamertag,
        hidden=hidden,
        has_birthday=has_birthday,
        birthday_month=birthday_month,
        birthday_upcoming_days=birthday_upcoming_days,
        joined_after=joined_after,
        joined_before=joined_before,
        last_message_after=last_message_after,
        last_message_before=last_message_before,
        level_min=level_min,
        level_max=level_max,
        balance_min=balance_min,
        balance_max=balance_max,
        dimensions=dimensions,
        sort_by=sort_by,
        sort_order=sort_order,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 25,
    cursor: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    thorny_ids: list[int] | None | Unset = UNSET,
    user_ids: list[int | str] | None | Unset = UNSET,
    gamertags: list[str] | None | Unset = UNSET,
    xuids: list[str] | None | Unset = UNSET,
    active: bool | None | Unset = True,
    patron: bool | None | Unset = UNSET,
    roles: list[str] | None | Unset = UNSET,
    whitelisted: bool | None | Unset = UNSET,
    has_gamertag: bool | None | Unset = UNSET,
    hidden: bool | None | Unset = UNSET,
    has_birthday: bool | None | Unset = UNSET,
    birthday_month: int | None | Unset = UNSET,
    birthday_upcoming_days: int | None | Unset = UNSET,
    joined_after: datetime.date | None | Unset = UNSET,
    joined_before: datetime.date | None | Unset = UNSET,
    last_message_after: datetime.datetime | None | Unset = UNSET,
    last_message_before: datetime.datetime | None | Unset = UNSET,
    level_min: int | None | Unset = UNSET,
    level_max: int | None | Unset = UNSET,
    balance_min: int | None | Unset = UNSET,
    balance_max: int | None | Unset = UNSET,
    dimensions: list[str] | None | Unset = UNSET,
    sort_by: UserSortBy | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
) -> Response[HTTPValidationError | PaginatedListUserOut]:
    """List Users

     Lists the guild's users, filtered and sorted, a page at a time.

    All filters are optional and combine with AND. List filters match any of
    their values; pass a list filter more than once, e.g. `thorny_ids=1&thorny_ids=2`.
    Only users still in the guild are returned unless `active=false`.

    Pass `next_cursor` from a response as `cursor` to get the next page.
    A cursor only works with the same filters and sorting it was made with.

    Args:
        limit (int | Unset): How many items to return. Default 25, max 100 Default: 25.
        cursor (None | str | Unset): The `next_cursor` from the previous page. Leave out for the
            first page
        search (None | str | Unset): Case-insensitive partial match on username, gamertag and
            whitelist
        thorny_ids (list[int] | None | Unset): Only these ThornyIDs
        user_ids (list[int | str] | None | Unset): Only these Discord user IDs
        gamertags (list[str] | None | Unset): Exact gamertag match, ignoring case
        xuids (list[str] | None | Unset): Only these XUIDs
        active (bool | None | Unset): In the guild or not. Defaults to true; pass false for users
            who left Default: True.
        patron (bool | None | Unset): Patrons only, or non-patrons only
        roles (list[str] | None | Unset): Only these roles
        whitelisted (bool | None | Unset): Has a whitelisted gamertag
        has_gamertag (bool | None | Unset): Has a linked gamertag
        hidden (bool | None | Unset): Hidden on the Live Map
        has_birthday (bool | None | Unset): Has a birthday set
        birthday_month (int | None | Unset): Birthday falls in this month (1-12)
        birthday_upcoming_days (int | None | Unset): Birthday falls within the next N days, today
            included
        joined_after (datetime.date | None | Unset): Joined on or after this date
        joined_before (datetime.date | None | Unset): Joined on or before this date
        last_message_after (datetime.datetime | None | Unset): Last gained XP at or after this
            time
        last_message_before (datetime.datetime | None | Unset): Last gained XP at or before this
            time
        level_min (int | None | Unset): Level at least
        level_max (int | None | Unset): Level at most
        balance_min (int | None | Unset): Balance at least
        balance_max (int | None | Unset): Balance at most
        dimensions (list[str] | None | Unset): Last known dimension
        sort_by (UserSortBy | Unset):
        sort_order (SortOrder | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PaginatedListUserOut]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        search=search,
        thorny_ids=thorny_ids,
        user_ids=user_ids,
        gamertags=gamertags,
        xuids=xuids,
        active=active,
        patron=patron,
        roles=roles,
        whitelisted=whitelisted,
        has_gamertag=has_gamertag,
        hidden=hidden,
        has_birthday=has_birthday,
        birthday_month=birthday_month,
        birthday_upcoming_days=birthday_upcoming_days,
        joined_after=joined_after,
        joined_before=joined_before,
        last_message_after=last_message_after,
        last_message_before=last_message_before,
        level_min=level_min,
        level_max=level_max,
        balance_min=balance_min,
        balance_max=balance_max,
        dimensions=dimensions,
        sort_by=sort_by,
        sort_order=sort_order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 25,
    cursor: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    thorny_ids: list[int] | None | Unset = UNSET,
    user_ids: list[int | str] | None | Unset = UNSET,
    gamertags: list[str] | None | Unset = UNSET,
    xuids: list[str] | None | Unset = UNSET,
    active: bool | None | Unset = True,
    patron: bool | None | Unset = UNSET,
    roles: list[str] | None | Unset = UNSET,
    whitelisted: bool | None | Unset = UNSET,
    has_gamertag: bool | None | Unset = UNSET,
    hidden: bool | None | Unset = UNSET,
    has_birthday: bool | None | Unset = UNSET,
    birthday_month: int | None | Unset = UNSET,
    birthday_upcoming_days: int | None | Unset = UNSET,
    joined_after: datetime.date | None | Unset = UNSET,
    joined_before: datetime.date | None | Unset = UNSET,
    last_message_after: datetime.datetime | None | Unset = UNSET,
    last_message_before: datetime.datetime | None | Unset = UNSET,
    level_min: int | None | Unset = UNSET,
    level_max: int | None | Unset = UNSET,
    balance_min: int | None | Unset = UNSET,
    balance_max: int | None | Unset = UNSET,
    dimensions: list[str] | None | Unset = UNSET,
    sort_by: UserSortBy | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
) -> HTTPValidationError | PaginatedListUserOut | None:
    """List Users

     Lists the guild's users, filtered and sorted, a page at a time.

    All filters are optional and combine with AND. List filters match any of
    their values; pass a list filter more than once, e.g. `thorny_ids=1&thorny_ids=2`.
    Only users still in the guild are returned unless `active=false`.

    Pass `next_cursor` from a response as `cursor` to get the next page.
    A cursor only works with the same filters and sorting it was made with.

    Args:
        limit (int | Unset): How many items to return. Default 25, max 100 Default: 25.
        cursor (None | str | Unset): The `next_cursor` from the previous page. Leave out for the
            first page
        search (None | str | Unset): Case-insensitive partial match on username, gamertag and
            whitelist
        thorny_ids (list[int] | None | Unset): Only these ThornyIDs
        user_ids (list[int | str] | None | Unset): Only these Discord user IDs
        gamertags (list[str] | None | Unset): Exact gamertag match, ignoring case
        xuids (list[str] | None | Unset): Only these XUIDs
        active (bool | None | Unset): In the guild or not. Defaults to true; pass false for users
            who left Default: True.
        patron (bool | None | Unset): Patrons only, or non-patrons only
        roles (list[str] | None | Unset): Only these roles
        whitelisted (bool | None | Unset): Has a whitelisted gamertag
        has_gamertag (bool | None | Unset): Has a linked gamertag
        hidden (bool | None | Unset): Hidden on the Live Map
        has_birthday (bool | None | Unset): Has a birthday set
        birthday_month (int | None | Unset): Birthday falls in this month (1-12)
        birthday_upcoming_days (int | None | Unset): Birthday falls within the next N days, today
            included
        joined_after (datetime.date | None | Unset): Joined on or after this date
        joined_before (datetime.date | None | Unset): Joined on or before this date
        last_message_after (datetime.datetime | None | Unset): Last gained XP at or after this
            time
        last_message_before (datetime.datetime | None | Unset): Last gained XP at or before this
            time
        level_min (int | None | Unset): Level at least
        level_max (int | None | Unset): Level at most
        balance_min (int | None | Unset): Balance at least
        balance_max (int | None | Unset): Balance at most
        dimensions (list[str] | None | Unset): Last known dimension
        sort_by (UserSortBy | Unset):
        sort_order (SortOrder | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PaginatedListUserOut
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
            search=search,
            thorny_ids=thorny_ids,
            user_ids=user_ids,
            gamertags=gamertags,
            xuids=xuids,
            active=active,
            patron=patron,
            roles=roles,
            whitelisted=whitelisted,
            has_gamertag=has_gamertag,
            hidden=hidden,
            has_birthday=has_birthday,
            birthday_month=birthday_month,
            birthday_upcoming_days=birthday_upcoming_days,
            joined_after=joined_after,
            joined_before=joined_before,
            last_message_after=last_message_after,
            last_message_before=last_message_before,
            level_min=level_min,
            level_max=level_max,
            balance_min=balance_min,
            balance_max=balance_max,
            dimensions=dimensions,
            sort_by=sort_by,
            sort_order=sort_order,
        )
    ).parsed

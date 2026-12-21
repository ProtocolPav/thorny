from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.reward_statistics_out import RewardStatisticsOut
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    window_days: int | Unset = 30,
    baseline_windows: int | Unset = 3,
    weeks: int | Unset = 12,
    items: list[str] | None | Unset = UNSET,
    quest_types: list[str] | None | Unset = UNSET,
    distribution_days: int | Unset = 90,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["window_days"] = window_days

    params["baseline_windows"] = baseline_windows

    params["weeks"] = weeks

    json_items: list[str] | None | Unset
    if isinstance(items, Unset):
        json_items = UNSET
    elif isinstance(items, list):
        json_items = items

    else:
        json_items = items
    params["items"] = json_items

    json_quest_types: list[str] | None | Unset
    if isinstance(quest_types, Unset):
        json_quest_types = UNSET
    elif isinstance(quest_types, list):
        json_quest_types = quest_types

    else:
        json_quest_types = quest_types
    params["quest_types"] = json_quest_types

    params["distribution_days"] = distribution_days

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/guilds/me/quests/rewards/statistics",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | RewardStatisticsOut | None:
    if response.status_code == 200:
        response_200 = RewardStatisticsOut.from_dict(response.json())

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
) -> Response[HTTPValidationError | RewardStatisticsOut]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    window_days: int | Unset = 30,
    baseline_windows: int | Unset = 3,
    weeks: int | Unset = 12,
    items: list[str] | None | Unset = UNSET,
    quest_types: list[str] | None | Unset = UNSET,
    distribution_days: int | Unset = 90,
) -> Response[HTTPValidationError | RewardStatisticsOut]:
    """Get Reward Statistics

     Get Reward Statistics

    Returns how much of each reward (every item, plus Nugs) players have received from quests:
    all time, in a recent window, against a baseline of earlier windows, and per week.
    A reward counts as given when the objective it belongs to was completed.

    Also returns how large Nugs rewards usually are, per objective and per quest type.
    Useful when choosing rewards, so admins can avoid ones that have been handed out a lot lately.

    Args:
        window_days (int | Unset): Length of the recent window in days. `recent_*` fields count
            rewards given in the last `window_days` days Default: 30.
        baseline_windows (int | Unset): How many windows before the recent one are averaged into
            `baseline_amount`. 0 turns the baseline off Default: 3.
        weeks (int | Unset): Number of rolling 7-day buckets to return in `weekly`, oldest first.
            0 returns none Default: 12.
        items (list[str] | None | Unset): Only return these items. When set, the balance (Nugs)
            entry is left out
        quest_types (list[str] | None | Unset): Only count rewards from quests of these types
        distribution_days (int | Unset): How many days back `balance_distribution` looks at, by
            quest start time Default: 90.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RewardStatisticsOut]
    """

    kwargs = _get_kwargs(
        window_days=window_days,
        baseline_windows=baseline_windows,
        weeks=weeks,
        items=items,
        quest_types=quest_types,
        distribution_days=distribution_days,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    window_days: int | Unset = 30,
    baseline_windows: int | Unset = 3,
    weeks: int | Unset = 12,
    items: list[str] | None | Unset = UNSET,
    quest_types: list[str] | None | Unset = UNSET,
    distribution_days: int | Unset = 90,
) -> HTTPValidationError | RewardStatisticsOut | None:
    """Get Reward Statistics

     Get Reward Statistics

    Returns how much of each reward (every item, plus Nugs) players have received from quests:
    all time, in a recent window, against a baseline of earlier windows, and per week.
    A reward counts as given when the objective it belongs to was completed.

    Also returns how large Nugs rewards usually are, per objective and per quest type.
    Useful when choosing rewards, so admins can avoid ones that have been handed out a lot lately.

    Args:
        window_days (int | Unset): Length of the recent window in days. `recent_*` fields count
            rewards given in the last `window_days` days Default: 30.
        baseline_windows (int | Unset): How many windows before the recent one are averaged into
            `baseline_amount`. 0 turns the baseline off Default: 3.
        weeks (int | Unset): Number of rolling 7-day buckets to return in `weekly`, oldest first.
            0 returns none Default: 12.
        items (list[str] | None | Unset): Only return these items. When set, the balance (Nugs)
            entry is left out
        quest_types (list[str] | None | Unset): Only count rewards from quests of these types
        distribution_days (int | Unset): How many days back `balance_distribution` looks at, by
            quest start time Default: 90.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RewardStatisticsOut
    """

    return sync_detailed(
        client=client,
        window_days=window_days,
        baseline_windows=baseline_windows,
        weeks=weeks,
        items=items,
        quest_types=quest_types,
        distribution_days=distribution_days,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    window_days: int | Unset = 30,
    baseline_windows: int | Unset = 3,
    weeks: int | Unset = 12,
    items: list[str] | None | Unset = UNSET,
    quest_types: list[str] | None | Unset = UNSET,
    distribution_days: int | Unset = 90,
) -> Response[HTTPValidationError | RewardStatisticsOut]:
    """Get Reward Statistics

     Get Reward Statistics

    Returns how much of each reward (every item, plus Nugs) players have received from quests:
    all time, in a recent window, against a baseline of earlier windows, and per week.
    A reward counts as given when the objective it belongs to was completed.

    Also returns how large Nugs rewards usually are, per objective and per quest type.
    Useful when choosing rewards, so admins can avoid ones that have been handed out a lot lately.

    Args:
        window_days (int | Unset): Length of the recent window in days. `recent_*` fields count
            rewards given in the last `window_days` days Default: 30.
        baseline_windows (int | Unset): How many windows before the recent one are averaged into
            `baseline_amount`. 0 turns the baseline off Default: 3.
        weeks (int | Unset): Number of rolling 7-day buckets to return in `weekly`, oldest first.
            0 returns none Default: 12.
        items (list[str] | None | Unset): Only return these items. When set, the balance (Nugs)
            entry is left out
        quest_types (list[str] | None | Unset): Only count rewards from quests of these types
        distribution_days (int | Unset): How many days back `balance_distribution` looks at, by
            quest start time Default: 90.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RewardStatisticsOut]
    """

    kwargs = _get_kwargs(
        window_days=window_days,
        baseline_windows=baseline_windows,
        weeks=weeks,
        items=items,
        quest_types=quest_types,
        distribution_days=distribution_days,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    window_days: int | Unset = 30,
    baseline_windows: int | Unset = 3,
    weeks: int | Unset = 12,
    items: list[str] | None | Unset = UNSET,
    quest_types: list[str] | None | Unset = UNSET,
    distribution_days: int | Unset = 90,
) -> HTTPValidationError | RewardStatisticsOut | None:
    """Get Reward Statistics

     Get Reward Statistics

    Returns how much of each reward (every item, plus Nugs) players have received from quests:
    all time, in a recent window, against a baseline of earlier windows, and per week.
    A reward counts as given when the objective it belongs to was completed.

    Also returns how large Nugs rewards usually are, per objective and per quest type.
    Useful when choosing rewards, so admins can avoid ones that have been handed out a lot lately.

    Args:
        window_days (int | Unset): Length of the recent window in days. `recent_*` fields count
            rewards given in the last `window_days` days Default: 30.
        baseline_windows (int | Unset): How many windows before the recent one are averaged into
            `baseline_amount`. 0 turns the baseline off Default: 3.
        weeks (int | Unset): Number of rolling 7-day buckets to return in `weekly`, oldest first.
            0 returns none Default: 12.
        items (list[str] | None | Unset): Only return these items. When set, the balance (Nugs)
            entry is left out
        quest_types (list[str] | None | Unset): Only count rewards from quests of these types
        distribution_days (int | Unset): How many days back `balance_distribution` looks at, by
            quest start time Default: 90.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RewardStatisticsOut
    """

    return (
        await asyncio_detailed(
            client=client,
            window_days=window_days,
            baseline_windows=baseline_windows,
            weeks=weeks,
            items=items,
            quest_types=quest_types,
            distribution_days=distribution_days,
        )
    ).parsed

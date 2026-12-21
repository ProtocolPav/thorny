from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.banner_out import BannerOut
    from ..models.rollback_data_out import RollbackDataOut
    from ..models.rollback_view_out import RollbackViewOut
    from ..models.title_out import TitleOut


T = TypeVar("T", bound="RollbackPlayerOut")


@_attrs_define
class RollbackPlayerOut:
    """
    Attributes:
        year (int): The year this Rollback covers
        thorny_id (int): The ThornyID of the player
        data_until (datetime.date): The last UTC day (inclusive) of data in this Rollback
        computed_at (datetime.datetime):
        version (int):
        view (RollbackViewOut):
        title (TitleOut):
        banner (BannerOut):
        hidden (list[str]): Slide keys with too little data to show
        data (RollbackDataOut):
        gamertag (None | str | Unset):
        whitelist (None | str | Unset):
    """

    year: int
    thorny_id: int
    data_until: datetime.date
    computed_at: datetime.datetime
    version: int
    view: RollbackViewOut
    title: TitleOut
    banner: BannerOut
    hidden: list[str]
    data: RollbackDataOut
    gamertag: None | str | Unset = UNSET
    whitelist: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        year = self.year

        thorny_id = self.thorny_id

        data_until = self.data_until.isoformat()

        computed_at = self.computed_at.isoformat()

        version = self.version

        view = self.view.to_dict()

        title = self.title.to_dict()

        banner = self.banner.to_dict()

        hidden = self.hidden

        data = self.data.to_dict()

        gamertag: None | str | Unset
        if isinstance(self.gamertag, Unset):
            gamertag = UNSET
        else:
            gamertag = self.gamertag

        whitelist: None | str | Unset
        if isinstance(self.whitelist, Unset):
            whitelist = UNSET
        else:
            whitelist = self.whitelist

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "year": year,
                "thorny_id": thorny_id,
                "data_until": data_until,
                "computed_at": computed_at,
                "version": version,
                "view": view,
                "title": title,
                "banner": banner,
                "hidden": hidden,
                "data": data,
            }
        )
        if gamertag is not UNSET:
            field_dict["gamertag"] = gamertag
        if whitelist is not UNSET:
            field_dict["whitelist"] = whitelist

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.banner_out import BannerOut
        from ..models.rollback_data_out import RollbackDataOut
        from ..models.rollback_view_out import RollbackViewOut
        from ..models.title_out import TitleOut

        d = dict(src_dict)
        year = d.pop("year")

        thorny_id = d.pop("thorny_id")

        data_until = datetime.date.fromisoformat(d.pop("data_until"))

        computed_at = datetime.datetime.fromisoformat(d.pop("computed_at"))

        version = d.pop("version")

        view = RollbackViewOut.from_dict(d.pop("view"))

        title = TitleOut.from_dict(d.pop("title"))

        banner = BannerOut.from_dict(d.pop("banner"))

        hidden = cast(list[str], d.pop("hidden"))

        data = RollbackDataOut.from_dict(d.pop("data"))

        def _parse_gamertag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gamertag = _parse_gamertag(d.pop("gamertag", UNSET))

        def _parse_whitelist(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        whitelist = _parse_whitelist(d.pop("whitelist", UNSET))

        rollback_player_out = cls(
            year=year,
            thorny_id=thorny_id,
            data_until=data_until,
            computed_at=computed_at,
            version=version,
            view=view,
            title=title,
            banner=banner,
            hidden=hidden,
            data=data,
            gamertag=gamertag,
            whitelist=whitelist,
        )

        rollback_player_out.additional_properties = d
        return rollback_player_out

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.hall_entry_out_title_key import HallEntryOutTitleKey
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.banner_out import BannerOut


T = TypeVar("T", bound="HallEntryOut")


@_attrs_define
class HallEntryOut:
    """
    Attributes:
        thorny_id (int):
        title_key (HallEntryOutTitleKey):
        banner (BannerOut):
        gamertag (None | str | Unset):
    """

    thorny_id: int
    title_key: HallEntryOutTitleKey
    banner: BannerOut
    gamertag: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        thorny_id = self.thorny_id

        title_key = self.title_key.value

        banner = self.banner.to_dict()

        gamertag: None | str | Unset
        if isinstance(self.gamertag, Unset):
            gamertag = UNSET
        else:
            gamertag = self.gamertag

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "thorny_id": thorny_id,
                "title_key": title_key,
                "banner": banner,
            }
        )
        if gamertag is not UNSET:
            field_dict["gamertag"] = gamertag

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.banner_out import BannerOut

        d = dict(src_dict)
        thorny_id = d.pop("thorny_id")

        title_key = HallEntryOutTitleKey(d.pop("title_key"))

        banner = BannerOut.from_dict(d.pop("banner"))

        def _parse_gamertag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gamertag = _parse_gamertag(d.pop("gamertag", UNSET))

        hall_entry_out = cls(
            thorny_id=thorny_id,
            title_key=title_key,
            banner=banner,
            gamertag=gamertag,
        )

        hall_entry_out.additional_properties = d
        return hall_entry_out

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

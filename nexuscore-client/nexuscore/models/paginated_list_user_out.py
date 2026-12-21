from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.user_out import UserOut


T = TypeVar("T", bound="PaginatedListUserOut")


@_attrs_define
class PaginatedListUserOut:
    """
    Attributes:
        total (int): How many items match the filters, ignoring pagination
        item_length (int): How many items are in this response
        next_cursor (None | str): Pass as `cursor` to get the next page. `null` on the last page
        items (list[UserOut]): The items on this page
    """

    total: int
    item_length: int
    next_cursor: None | str
    items: list[UserOut]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total = self.total

        item_length = self.item_length

        next_cursor: None | str
        next_cursor = self.next_cursor

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total": total,
                "item_length": item_length,
                "next_cursor": next_cursor,
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_out import UserOut

        d = dict(src_dict)
        total = d.pop("total")

        item_length = d.pop("item_length")

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = UserOut.from_dict(items_item_data)

            items.append(items_item)

        paginated_list_user_out = cls(
            total=total,
            item_length=item_length,
            next_cursor=next_cursor,
            items=items,
        )

        paginated_list_user_out.additional_properties = d
        return paginated_list_user_out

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

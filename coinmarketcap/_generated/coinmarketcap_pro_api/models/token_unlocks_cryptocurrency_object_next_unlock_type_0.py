from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item import TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem





T = TypeVar("T", bound="TokenUnlocksCryptocurrencyObjectNextUnlockType0")



@_attrs_define
class TokenUnlocksCryptocurrencyObjectNextUnlockType0:
    """ The coin's next unlock. Unless `include_small_unlocks=true`, it is the next unlock that isn't small. `null` when
    there is none, for example after vesting has finished.

        Attributes:
            date (datetime.datetime | Unset): Time of the unlock.
            amount (float | Unset): Tokens released.
            amount_percentage (float | Unset): `amount` as percentage points of max supply.
            is_small_unlock (bool | Unset): `true` when CoinMarketCap counts this unlock as small, the same rule as the
                website's **Small Unlocks** toggle. Can only be `true` with `include_small_unlocks=true`.
            allocations (list[TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem] | Unset): How the unlock
                splits between the coin's allocations.
     """

    date: datetime.datetime | Unset = UNSET
    amount: float | Unset = UNSET
    amount_percentage: float | Unset = UNSET
    is_small_unlock: bool | Unset = UNSET
    allocations: list[TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item import TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        amount = self.amount

        amount_percentage = self.amount_percentage

        is_small_unlock = self.is_small_unlock

        allocations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allocations, Unset):
            allocations = []
            for allocations_item_data in self.allocations:
                allocations_item = allocations_item_data.to_dict()
                allocations.append(allocations_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if amount_percentage is not UNSET:
            field_dict["amount_percentage"] = amount_percentage
        if is_small_unlock is not UNSET:
            field_dict["is_small_unlock"] = is_small_unlock
        if allocations is not UNSET:
            field_dict["allocations"] = allocations

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item import TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.datetime | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = isoparse(_date)




        amount = d.pop("amount", UNSET)

        amount_percentage = d.pop("amount_percentage", UNSET)

        is_small_unlock = d.pop("is_small_unlock", UNSET)

        _allocations = d.pop("allocations", UNSET)
        allocations: list[TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem] | Unset = UNSET
        if _allocations is not UNSET:
            allocations = []
            for allocations_item_data in _allocations:
                allocations_item = TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem.from_dict(allocations_item_data)



                allocations.append(allocations_item)


        token_unlocks_cryptocurrency_object_next_unlock_type_0 = cls(
            date=date,
            amount=amount,
            amount_percentage=amount_percentage,
            is_small_unlock=is_small_unlock,
            allocations=allocations,
        )


        token_unlocks_cryptocurrency_object_next_unlock_type_0.additional_properties = d
        return token_unlocks_cryptocurrency_object_next_unlock_type_0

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

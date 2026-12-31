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
  from ..models.token_unlock_events_results_object_events_item_allocations_item import TokenUnlockEventsResultsObjectEventsItemAllocationsItem
  from ..models.token_unlock_events_results_object_events_item_quotes_item import TokenUnlockEventsResultsObjectEventsItemQuotesItem





T = TypeVar("T", bound="TokenUnlockEventsResultsObjectEventsItem")



@_attrs_define
class TokenUnlockEventsResultsObjectEventsItem:
    """ One unlock event.

        Attributes:
            date (datetime.datetime | Unset): Time of the unlock.
            amount (float | Unset): Tokens released.
            amount_percentage (float | None | Unset): `amount` as percentage points of the coin's supply base (`1.1458`
                means 1.1458%), the same base as in [/v5/cryptocurrency/token-unlocks/list](/pro-api-
                reference/cryptocurrency#token-unlocks-list).
            is_small_unlock (bool | Unset): `true` when CoinMarketCap counts this unlock as small, the same rule as the
                website's **Small Unlocks** toggle. Can only be `true` with `include_small_unlocks=true`.
            allocations (list[TokenUnlockEventsResultsObjectEventsItemAllocationsItem] | Unset): How the unlock splits
                between the coin's allocations.
            quotes (list[TokenUnlockEventsResultsObjectEventsItemQuotesItem] | Unset): Value of the unlock, one entry per
                convert currency.
     """

    date: datetime.datetime | Unset = UNSET
    amount: float | Unset = UNSET
    amount_percentage: float | None | Unset = UNSET
    is_small_unlock: bool | Unset = UNSET
    allocations: list[TokenUnlockEventsResultsObjectEventsItemAllocationsItem] | Unset = UNSET
    quotes: list[TokenUnlockEventsResultsObjectEventsItemQuotesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.token_unlock_events_results_object_events_item_allocations_item import TokenUnlockEventsResultsObjectEventsItemAllocationsItem
        from ..models.token_unlock_events_results_object_events_item_quotes_item import TokenUnlockEventsResultsObjectEventsItemQuotesItem
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        amount = self.amount

        amount_percentage: float | None | Unset
        if isinstance(self.amount_percentage, Unset):
            amount_percentage = UNSET
        else:
            amount_percentage = self.amount_percentage

        is_small_unlock = self.is_small_unlock

        allocations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allocations, Unset):
            allocations = []
            for allocations_item_data in self.allocations:
                allocations_item = allocations_item_data.to_dict()
                allocations.append(allocations_item)



        quotes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quotes, Unset):
            quotes = []
            for quotes_item_data in self.quotes:
                quotes_item = quotes_item_data.to_dict()
                quotes.append(quotes_item)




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
        if quotes is not UNSET:
            field_dict["quotes"] = quotes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_unlock_events_results_object_events_item_allocations_item import TokenUnlockEventsResultsObjectEventsItemAllocationsItem
        from ..models.token_unlock_events_results_object_events_item_quotes_item import TokenUnlockEventsResultsObjectEventsItemQuotesItem
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.datetime | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = isoparse(_date)




        amount = d.pop("amount", UNSET)

        def _parse_amount_percentage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount_percentage = _parse_amount_percentage(d.pop("amount_percentage", UNSET))


        is_small_unlock = d.pop("is_small_unlock", UNSET)

        _allocations = d.pop("allocations", UNSET)
        allocations: list[TokenUnlockEventsResultsObjectEventsItemAllocationsItem] | Unset = UNSET
        if _allocations is not UNSET:
            allocations = []
            for allocations_item_data in _allocations:
                allocations_item = TokenUnlockEventsResultsObjectEventsItemAllocationsItem.from_dict(allocations_item_data)



                allocations.append(allocations_item)


        _quotes = d.pop("quotes", UNSET)
        quotes: list[TokenUnlockEventsResultsObjectEventsItemQuotesItem] | Unset = UNSET
        if _quotes is not UNSET:
            quotes = []
            for quotes_item_data in _quotes:
                quotes_item = TokenUnlockEventsResultsObjectEventsItemQuotesItem.from_dict(quotes_item_data)



                quotes.append(quotes_item)


        token_unlock_events_results_object_events_item = cls(
            date=date,
            amount=amount,
            amount_percentage=amount_percentage,
            is_small_unlock=is_small_unlock,
            allocations=allocations,
            quotes=quotes,
        )


        token_unlock_events_results_object_events_item.additional_properties = d
        return token_unlock_events_results_object_events_item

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

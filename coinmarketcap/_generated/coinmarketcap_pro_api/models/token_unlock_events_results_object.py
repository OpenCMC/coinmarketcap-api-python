from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.token_unlock_events_results_object_events_item import TokenUnlockEventsResultsObjectEventsItem





T = TypeVar("T", bound="TokenUnlockEventsResultsObject")



@_attrs_define
class TokenUnlockEventsResultsObject:
    """ Results of your query returned as an object.

        Example:
            {'crypto_id': 30171, 'name': 'Ethena', 'symbol': 'ENA', 'slug': 'ethena', 'events': [{'date':
                '2027-01-05T00:00:00.000Z', 'amount': 171875000, 'amount_percentage': 1.1458, 'is_small_unlock': False,
                'allocations': [{'allocation_name': 'Private Sale investor', 'vesting_type': 'linear', 'amount': 78125000},
                {'allocation_name': 'Team/Advisors/Contractors', 'vesting_type': 'linear', 'amount': 93750000}], 'quotes':
                [{'crypto_id': 2781, 'symbol': 'USD', 'value': 21064109.86968861, 'last_updated': '2026-12-29T08:31:17.133Z'}]},
                {'date': '2027-02-05T00:00:00.000Z', 'amount': 171875000, 'amount_percentage': 1.1458, 'is_small_unlock': False,
                'allocations': [{'allocation_name': 'Private Sale investor', 'vesting_type': 'linear', 'amount': 78125000},
                {'allocation_name': 'Team/Advisors/Contractors', 'vesting_type': 'linear', 'amount': 93750000}], 'quotes':
                [{'crypto_id': 2781, 'symbol': 'USD', 'value': 21064109.86968861, 'last_updated':
                '2026-12-29T08:31:17.133Z'}]}], 'total_size': 15, 'has_more': True}

        Attributes:
            crypto_id (int | Unset): CoinMarketCap cryptocurrency ID. Example: 30171.
            name (str | Unset): Cryptocurrency name. Example: Ethena.
            symbol (str | Unset): Cryptocurrency symbol. Example: ENA.
            slug (str | Unset): Cryptocurrency slug. Example: ethena.
            events (list[TokenUnlockEventsResultsObjectEventsItem] | Unset): One object per unlock date, ordered as `type`
                describes. Empty when the coin has no events of this type.
            total_size (int | Unset): Total number of events of this type across all pages. Example: 39.
            has_more (bool | Unset): `true` if more events exist beyond this page, else `false`. Example: True.
     """

    crypto_id: int | Unset = UNSET
    name: str | Unset = UNSET
    symbol: str | Unset = UNSET
    slug: str | Unset = UNSET
    events: list[TokenUnlockEventsResultsObjectEventsItem] | Unset = UNSET
    total_size: int | Unset = UNSET
    has_more: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.token_unlock_events_results_object_events_item import TokenUnlockEventsResultsObjectEventsItem
        crypto_id = self.crypto_id

        name = self.name

        symbol = self.symbol

        slug = self.slug

        events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.to_dict()
                events.append(events_item)



        total_size = self.total_size

        has_more = self.has_more


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id
        if name is not UNSET:
            field_dict["name"] = name
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if slug is not UNSET:
            field_dict["slug"] = slug
        if events is not UNSET:
            field_dict["events"] = events
        if total_size is not UNSET:
            field_dict["total_size"] = total_size
        if has_more is not UNSET:
            field_dict["has_more"] = has_more

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_unlock_events_results_object_events_item import TokenUnlockEventsResultsObjectEventsItem
        d = dict(src_dict)
        crypto_id = d.pop("crypto_id", UNSET)

        name = d.pop("name", UNSET)

        symbol = d.pop("symbol", UNSET)

        slug = d.pop("slug", UNSET)

        _events = d.pop("events", UNSET)
        events: list[TokenUnlockEventsResultsObjectEventsItem] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = TokenUnlockEventsResultsObjectEventsItem.from_dict(events_item_data)



                events.append(events_item)


        total_size = d.pop("total_size", UNSET)

        has_more = d.pop("has_more", UNSET)

        token_unlock_events_results_object = cls(
            crypto_id=crypto_id,
            name=name,
            symbol=symbol,
            slug=slug,
            events=events,
            total_size=total_size,
            has_more=has_more,
        )


        token_unlock_events_results_object.additional_properties = d
        return token_unlock_events_results_object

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

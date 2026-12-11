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
  from ..models.token_unlock_allocations_results_object_cryptocurrencies_item_allocations_item import TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem





T = TypeVar("T", bound="TokenUnlockAllocationsResultsObjectCryptocurrenciesItem")



@_attrs_define
class TokenUnlockAllocationsResultsObjectCryptocurrenciesItem:
    """ 
        Attributes:
            crypto_id (int | Unset): CoinMarketCap cryptocurrency ID. Example: 11841.
            name (str | Unset): Cryptocurrency name. Example: Arbitrum.
            symbol (str | Unset): Cryptocurrency symbol. Example: ARB.
            slug (str | Unset): Cryptocurrency slug. Example: arbitrum.
            max_supply (float | None | Unset): Max supply, the base for every `*_percentage` field. `null` when the supply
                has no cap.
            schedule_last_updated (datetime.datetime | Unset): When CoinMarketCap last updated this coin's unlock schedule.
            allocations (list[TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem] | Unset): One entry
                per allocation, in the project's own order.
     """

    crypto_id: int | Unset = UNSET
    name: str | Unset = UNSET
    symbol: str | Unset = UNSET
    slug: str | Unset = UNSET
    max_supply: float | None | Unset = UNSET
    schedule_last_updated: datetime.datetime | Unset = UNSET
    allocations: list[TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.token_unlock_allocations_results_object_cryptocurrencies_item_allocations_item import TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem
        crypto_id = self.crypto_id

        name = self.name

        symbol = self.symbol

        slug = self.slug

        max_supply: float | None | Unset
        if isinstance(self.max_supply, Unset):
            max_supply = UNSET
        else:
            max_supply = self.max_supply

        schedule_last_updated: str | Unset = UNSET
        if not isinstance(self.schedule_last_updated, Unset):
            schedule_last_updated = self.schedule_last_updated.isoformat()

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
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id
        if name is not UNSET:
            field_dict["name"] = name
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if slug is not UNSET:
            field_dict["slug"] = slug
        if max_supply is not UNSET:
            field_dict["max_supply"] = max_supply
        if schedule_last_updated is not UNSET:
            field_dict["schedule_last_updated"] = schedule_last_updated
        if allocations is not UNSET:
            field_dict["allocations"] = allocations

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_unlock_allocations_results_object_cryptocurrencies_item_allocations_item import TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem
        d = dict(src_dict)
        crypto_id = d.pop("crypto_id", UNSET)

        name = d.pop("name", UNSET)

        symbol = d.pop("symbol", UNSET)

        slug = d.pop("slug", UNSET)

        def _parse_max_supply(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_supply = _parse_max_supply(d.pop("max_supply", UNSET))


        _schedule_last_updated = d.pop("schedule_last_updated", UNSET)
        schedule_last_updated: datetime.datetime | Unset
        if isinstance(_schedule_last_updated,  Unset):
            schedule_last_updated = UNSET
        else:
            schedule_last_updated = isoparse(_schedule_last_updated)




        _allocations = d.pop("allocations", UNSET)
        allocations: list[TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem] | Unset = UNSET
        if _allocations is not UNSET:
            allocations = []
            for allocations_item_data in _allocations:
                allocations_item = TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem.from_dict(allocations_item_data)



                allocations.append(allocations_item)


        token_unlock_allocations_results_object_cryptocurrencies_item = cls(
            crypto_id=crypto_id,
            name=name,
            symbol=symbol,
            slug=slug,
            max_supply=max_supply,
            schedule_last_updated=schedule_last_updated,
            allocations=allocations,
        )


        token_unlock_allocations_results_object_cryptocurrencies_item.additional_properties = d
        return token_unlock_allocations_results_object_cryptocurrencies_item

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

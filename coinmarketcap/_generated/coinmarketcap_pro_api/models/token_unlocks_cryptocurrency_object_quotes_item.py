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






T = TypeVar("T", bound="TokenUnlocksCryptocurrencyObjectQuotesItem")



@_attrs_define
class TokenUnlocksCryptocurrencyObjectQuotesItem:
    """ 
        Attributes:
            crypto_id (int | Unset): CoinMarketCap ID of the convert currency (e.g. `2781` for USD). Example: 2781.
            symbol (str | Unset): Symbol of the convert currency (e.g. `USD`). Example: USD.
            price (float | Unset): The coin's latest price in the convert currency.
            unlocked_market_cap (float | Unset): Unlocked market cap (UMC): `price` × `unlocked_amount`.
            next_unlock_value (float | None | Unset): Value of the next unlock: `price` × `next_unlock.amount`. `null` when
                `next_unlock` is `null`.
            last_updated (datetime.datetime | Unset): Time of the price used.
     """

    crypto_id: int | Unset = UNSET
    symbol: str | Unset = UNSET
    price: float | Unset = UNSET
    unlocked_market_cap: float | Unset = UNSET
    next_unlock_value: float | None | Unset = UNSET
    last_updated: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        crypto_id = self.crypto_id

        symbol = self.symbol

        price = self.price

        unlocked_market_cap = self.unlocked_market_cap

        next_unlock_value: float | None | Unset
        if isinstance(self.next_unlock_value, Unset):
            next_unlock_value = UNSET
        else:
            next_unlock_value = self.next_unlock_value

        last_updated: str | Unset = UNSET
        if not isinstance(self.last_updated, Unset):
            last_updated = self.last_updated.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if price is not UNSET:
            field_dict["price"] = price
        if unlocked_market_cap is not UNSET:
            field_dict["unlocked_market_cap"] = unlocked_market_cap
        if next_unlock_value is not UNSET:
            field_dict["next_unlock_value"] = next_unlock_value
        if last_updated is not UNSET:
            field_dict["last_updated"] = last_updated

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        crypto_id = d.pop("crypto_id", UNSET)

        symbol = d.pop("symbol", UNSET)

        price = d.pop("price", UNSET)

        unlocked_market_cap = d.pop("unlocked_market_cap", UNSET)

        def _parse_next_unlock_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        next_unlock_value = _parse_next_unlock_value(d.pop("next_unlock_value", UNSET))


        _last_updated = d.pop("last_updated", UNSET)
        last_updated: datetime.datetime | Unset
        if isinstance(_last_updated,  Unset):
            last_updated = UNSET
        else:
            last_updated = isoparse(_last_updated)




        token_unlocks_cryptocurrency_object_quotes_item = cls(
            crypto_id=crypto_id,
            symbol=symbol,
            price=price,
            unlocked_market_cap=unlocked_market_cap,
            next_unlock_value=next_unlock_value,
            last_updated=last_updated,
        )


        token_unlocks_cryptocurrency_object_quotes_item.additional_properties = d
        return token_unlocks_cryptocurrency_object_quotes_item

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

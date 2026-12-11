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






T = TypeVar("T", bound="DerivativesCryptoMarketPairsListLatestResultsObjectMarketPairsItemQuotesItem")



@_attrs_define
class DerivativesCryptoMarketPairsListLatestResultsObjectMarketPairsItemQuotesItem:
    """ 
        Attributes:
            convert_id (int | Unset): CoinMarketCap ID of the conversion currency. Example: 2781.
            convert_symbol (str | Unset): Symbol of the conversion currency. Example: USD.
            price (float | Unset): Normalized last price in the conversion currency. Example: 80470.69372308.
            volume_24h (float | Unset): Normalized 24h trade volume in the conversion currency. Example: 55231696622.35106.
            open_interest (float | Unset): Normalized open interest in the conversion currency. Example: 5000000.
            last_updated (datetime.datetime | Unset): Timestamp (RFC 3339 UTC) of the last update. Example:
                2026-05-15T06:36:15.586Z.
     """

    convert_id: int | Unset = UNSET
    convert_symbol: str | Unset = UNSET
    price: float | Unset = UNSET
    volume_24h: float | Unset = UNSET
    open_interest: float | Unset = UNSET
    last_updated: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        convert_id = self.convert_id

        convert_symbol = self.convert_symbol

        price = self.price

        volume_24h = self.volume_24h

        open_interest = self.open_interest

        last_updated: str | Unset = UNSET
        if not isinstance(self.last_updated, Unset):
            last_updated = self.last_updated.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if convert_id is not UNSET:
            field_dict["convert_id"] = convert_id
        if convert_symbol is not UNSET:
            field_dict["convert_symbol"] = convert_symbol
        if price is not UNSET:
            field_dict["price"] = price
        if volume_24h is not UNSET:
            field_dict["volume_24h"] = volume_24h
        if open_interest is not UNSET:
            field_dict["open_interest"] = open_interest
        if last_updated is not UNSET:
            field_dict["last_updated"] = last_updated

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        convert_id = d.pop("convert_id", UNSET)

        convert_symbol = d.pop("convert_symbol", UNSET)

        price = d.pop("price", UNSET)

        volume_24h = d.pop("volume_24h", UNSET)

        open_interest = d.pop("open_interest", UNSET)

        _last_updated = d.pop("last_updated", UNSET)
        last_updated: datetime.datetime | Unset
        if isinstance(_last_updated,  Unset):
            last_updated = UNSET
        else:
            last_updated = isoparse(_last_updated)




        derivatives_crypto_market_pairs_list_latest_results_object_market_pairs_item_quotes_item = cls(
            convert_id=convert_id,
            convert_symbol=convert_symbol,
            price=price,
            volume_24h=volume_24h,
            open_interest=open_interest,
            last_updated=last_updated,
        )


        derivatives_crypto_market_pairs_list_latest_results_object_market_pairs_item_quotes_item.additional_properties = d
        return derivatives_crypto_market_pairs_list_latest_results_object_market_pairs_item_quotes_item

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

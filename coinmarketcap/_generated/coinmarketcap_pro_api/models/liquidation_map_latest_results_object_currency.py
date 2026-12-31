from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="LiquidationMapLatestResultsObjectCurrency")



@_attrs_define
class LiquidationMapLatestResultsObjectCurrency:
    """ The currency of every price and amount, except the `*_base` amounts, which are in the coin.

        Attributes:
            symbol (str | Unset): Currency symbol. Example: USD.
            crypto_id (int | Unset): CoinMarketCap ID of the currency. Example: 2781.
     """

    symbol: str | Unset = UNSET
    crypto_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        symbol = self.symbol

        crypto_id = self.crypto_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        symbol = d.pop("symbol", UNSET)

        crypto_id = d.pop("crypto_id", UNSET)

        liquidation_map_latest_results_object_currency = cls(
            symbol=symbol,
            crypto_id=crypto_id,
        )


        liquidation_map_latest_results_object_currency.additional_properties = d
        return liquidation_map_latest_results_object_currency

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

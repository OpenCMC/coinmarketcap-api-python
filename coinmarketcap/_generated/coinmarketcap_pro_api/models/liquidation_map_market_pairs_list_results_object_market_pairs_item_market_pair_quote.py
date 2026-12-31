from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote_currency_type import check_liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote_currency_type
from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote_currency_type import LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuoteCurrencyType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote")



@_attrs_define
class LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote:
    """ The quote currency of the market.

        Attributes:
            currency_id (int | Unset): CoinMarketCap ID of the currency.
            currency_symbol (str | Unset): CoinMarketCap symbol of the currency.
            exchange_symbol (str | Unset): Symbol of the currency on the exchange.
            currency_type (LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuoteCurrencyType | Unset):
                Type of the currency.
     """

    currency_id: int | Unset = UNSET
    currency_symbol: str | Unset = UNSET
    exchange_symbol: str | Unset = UNSET
    currency_type: LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuoteCurrencyType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        currency_id = self.currency_id

        currency_symbol = self.currency_symbol

        exchange_symbol = self.exchange_symbol

        currency_type: str | Unset = UNSET
        if not isinstance(self.currency_type, Unset):
            currency_type = self.currency_type



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if currency_id is not UNSET:
            field_dict["currency_id"] = currency_id
        if currency_symbol is not UNSET:
            field_dict["currency_symbol"] = currency_symbol
        if exchange_symbol is not UNSET:
            field_dict["exchange_symbol"] = exchange_symbol
        if currency_type is not UNSET:
            field_dict["currency_type"] = currency_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency_id = d.pop("currency_id", UNSET)

        currency_symbol = d.pop("currency_symbol", UNSET)

        exchange_symbol = d.pop("exchange_symbol", UNSET)

        _currency_type = d.pop("currency_type", UNSET)
        currency_type: LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuoteCurrencyType | Unset
        if isinstance(_currency_type,  Unset):
            currency_type = UNSET
        else:
            currency_type = check_liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote_currency_type(_currency_type)




        liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote = cls(
            currency_id=currency_id,
            currency_symbol=currency_symbol,
            exchange_symbol=exchange_symbol,
            currency_type=currency_type,
        )


        liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote.additional_properties = d
        return liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_category import check_liquidation_map_market_pairs_list_results_object_market_pairs_item_category
from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_category import LiquidationMapMarketPairsListResultsObjectMarketPairsItemCategory
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_exchange import LiquidationMapMarketPairsListResultsObjectMarketPairsItemExchange
  from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_base import LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairBase
  from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote import LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote





T = TypeVar("T", bound="LiquidationMapMarketPairsListResultsObjectMarketPairsItem")



@_attrs_define
class LiquidationMapMarketPairsListResultsObjectMarketPairsItem:
    """ 
        Attributes:
            category (LiquidationMapMarketPairsListResultsObjectMarketPairsItemCategory | Unset): Type of derivatives
                market.
            method (str | Unset): Where the levels come from. `exact` is Hyperliquid. Example: exact.
            exchange (LiquidationMapMarketPairsListResultsObjectMarketPairsItemExchange | Unset): The exchange the market
                trades on.
            market_id (int | Unset): CoinMarketCap market ID. Example: 1351165.
            market_pair (str | Unset): Name of the market pair. Example: BTC/USDC.
            market_pair_base (LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairBase | Unset): The base
                currency of the market.
            market_pair_quote (LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote | Unset): The quote
                currency of the market.
            first_historical_data (datetime.datetime | Unset): Time of the market's first snapshot.
     """

    category: LiquidationMapMarketPairsListResultsObjectMarketPairsItemCategory | Unset = UNSET
    method: str | Unset = UNSET
    exchange: LiquidationMapMarketPairsListResultsObjectMarketPairsItemExchange | Unset = UNSET
    market_id: int | Unset = UNSET
    market_pair: str | Unset = UNSET
    market_pair_base: LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairBase | Unset = UNSET
    market_pair_quote: LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote | Unset = UNSET
    first_historical_data: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_exchange import LiquidationMapMarketPairsListResultsObjectMarketPairsItemExchange
        from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_base import LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairBase
        from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote import LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote
        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category


        method = self.method

        exchange: dict[str, Any] | Unset = UNSET
        if not isinstance(self.exchange, Unset):
            exchange = self.exchange.to_dict()

        market_id = self.market_id

        market_pair = self.market_pair

        market_pair_base: dict[str, Any] | Unset = UNSET
        if not isinstance(self.market_pair_base, Unset):
            market_pair_base = self.market_pair_base.to_dict()

        market_pair_quote: dict[str, Any] | Unset = UNSET
        if not isinstance(self.market_pair_quote, Unset):
            market_pair_quote = self.market_pair_quote.to_dict()

        first_historical_data: str | Unset = UNSET
        if not isinstance(self.first_historical_data, Unset):
            first_historical_data = self.first_historical_data.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if category is not UNSET:
            field_dict["category"] = category
        if method is not UNSET:
            field_dict["method"] = method
        if exchange is not UNSET:
            field_dict["exchange"] = exchange
        if market_id is not UNSET:
            field_dict["market_id"] = market_id
        if market_pair is not UNSET:
            field_dict["market_pair"] = market_pair
        if market_pair_base is not UNSET:
            field_dict["market_pair_base"] = market_pair_base
        if market_pair_quote is not UNSET:
            field_dict["market_pair_quote"] = market_pair_quote
        if first_historical_data is not UNSET:
            field_dict["first_historical_data"] = first_historical_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_exchange import LiquidationMapMarketPairsListResultsObjectMarketPairsItemExchange
        from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_base import LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairBase
        from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item_market_pair_quote import LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote
        d = dict(src_dict)
        _category = d.pop("category", UNSET)
        category: LiquidationMapMarketPairsListResultsObjectMarketPairsItemCategory | Unset
        if isinstance(_category,  Unset):
            category = UNSET
        else:
            category = check_liquidation_map_market_pairs_list_results_object_market_pairs_item_category(_category)




        method = d.pop("method", UNSET)

        _exchange = d.pop("exchange", UNSET)
        exchange: LiquidationMapMarketPairsListResultsObjectMarketPairsItemExchange | Unset
        if isinstance(_exchange,  Unset):
            exchange = UNSET
        else:
            exchange = LiquidationMapMarketPairsListResultsObjectMarketPairsItemExchange.from_dict(_exchange)




        market_id = d.pop("market_id", UNSET)

        market_pair = d.pop("market_pair", UNSET)

        _market_pair_base = d.pop("market_pair_base", UNSET)
        market_pair_base: LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairBase | Unset
        if isinstance(_market_pair_base,  Unset):
            market_pair_base = UNSET
        else:
            market_pair_base = LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairBase.from_dict(_market_pair_base)




        _market_pair_quote = d.pop("market_pair_quote", UNSET)
        market_pair_quote: LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote | Unset
        if isinstance(_market_pair_quote,  Unset):
            market_pair_quote = UNSET
        else:
            market_pair_quote = LiquidationMapMarketPairsListResultsObjectMarketPairsItemMarketPairQuote.from_dict(_market_pair_quote)




        _first_historical_data = d.pop("first_historical_data", UNSET)
        first_historical_data: datetime.datetime | Unset
        if isinstance(_first_historical_data,  Unset):
            first_historical_data = UNSET
        else:
            first_historical_data = isoparse(_first_historical_data)




        liquidation_map_market_pairs_list_results_object_market_pairs_item = cls(
            category=category,
            method=method,
            exchange=exchange,
            market_id=market_id,
            market_pair=market_pair,
            market_pair_base=market_pair_base,
            market_pair_quote=market_pair_quote,
            first_historical_data=first_historical_data,
        )


        liquidation_map_market_pairs_list_results_object_market_pairs_item.additional_properties = d
        return liquidation_map_market_pairs_list_results_object_market_pairs_item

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

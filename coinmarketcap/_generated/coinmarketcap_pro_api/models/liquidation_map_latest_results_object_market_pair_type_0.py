from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.liquidation_map_latest_results_object_market_pair_type_0_category import check_liquidation_map_latest_results_object_market_pair_type_0_category
from ..models.liquidation_map_latest_results_object_market_pair_type_0_category import LiquidationMapLatestResultsObjectMarketPairType0Category
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.liquidation_map_latest_results_object_market_pair_type_0_exchange import LiquidationMapLatestResultsObjectMarketPairType0Exchange
  from ..models.liquidation_map_latest_results_object_market_pair_type_0_market_pair_base import LiquidationMapLatestResultsObjectMarketPairType0MarketPairBase
  from ..models.liquidation_map_latest_results_object_market_pair_type_0_market_pair_quote import LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuote





T = TypeVar("T", bound="LiquidationMapLatestResultsObjectMarketPairType0")



@_attrs_define
class LiquidationMapLatestResultsObjectMarketPairType0:
    """ The market when you pass `market_id`, else `null`.

        Attributes:
            category (LiquidationMapLatestResultsObjectMarketPairType0Category | Unset): Type of derivatives market.
            exchange (LiquidationMapLatestResultsObjectMarketPairType0Exchange | Unset): The exchange the market trades on.
            market_id (int | Unset): CoinMarketCap market ID. Example: 1351165.
            market_pair (str | Unset): Name of the market pair. Example: BTC/USDC.
            market_pair_base (LiquidationMapLatestResultsObjectMarketPairType0MarketPairBase | Unset): The base currency of
                the market.
            market_pair_quote (LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuote | Unset): The quote currency
                of the market.
     """

    category: LiquidationMapLatestResultsObjectMarketPairType0Category | Unset = UNSET
    exchange: LiquidationMapLatestResultsObjectMarketPairType0Exchange | Unset = UNSET
    market_id: int | Unset = UNSET
    market_pair: str | Unset = UNSET
    market_pair_base: LiquidationMapLatestResultsObjectMarketPairType0MarketPairBase | Unset = UNSET
    market_pair_quote: LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuote | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.liquidation_map_latest_results_object_market_pair_type_0_exchange import LiquidationMapLatestResultsObjectMarketPairType0Exchange
        from ..models.liquidation_map_latest_results_object_market_pair_type_0_market_pair_base import LiquidationMapLatestResultsObjectMarketPairType0MarketPairBase
        from ..models.liquidation_map_latest_results_object_market_pair_type_0_market_pair_quote import LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuote
        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category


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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if category is not UNSET:
            field_dict["category"] = category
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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.liquidation_map_latest_results_object_market_pair_type_0_exchange import LiquidationMapLatestResultsObjectMarketPairType0Exchange
        from ..models.liquidation_map_latest_results_object_market_pair_type_0_market_pair_base import LiquidationMapLatestResultsObjectMarketPairType0MarketPairBase
        from ..models.liquidation_map_latest_results_object_market_pair_type_0_market_pair_quote import LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuote
        d = dict(src_dict)
        _category = d.pop("category", UNSET)
        category: LiquidationMapLatestResultsObjectMarketPairType0Category | Unset
        if isinstance(_category,  Unset):
            category = UNSET
        else:
            category = check_liquidation_map_latest_results_object_market_pair_type_0_category(_category)




        _exchange = d.pop("exchange", UNSET)
        exchange: LiquidationMapLatestResultsObjectMarketPairType0Exchange | Unset
        if isinstance(_exchange,  Unset):
            exchange = UNSET
        else:
            exchange = LiquidationMapLatestResultsObjectMarketPairType0Exchange.from_dict(_exchange)




        market_id = d.pop("market_id", UNSET)

        market_pair = d.pop("market_pair", UNSET)

        _market_pair_base = d.pop("market_pair_base", UNSET)
        market_pair_base: LiquidationMapLatestResultsObjectMarketPairType0MarketPairBase | Unset
        if isinstance(_market_pair_base,  Unset):
            market_pair_base = UNSET
        else:
            market_pair_base = LiquidationMapLatestResultsObjectMarketPairType0MarketPairBase.from_dict(_market_pair_base)




        _market_pair_quote = d.pop("market_pair_quote", UNSET)
        market_pair_quote: LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuote | Unset
        if isinstance(_market_pair_quote,  Unset):
            market_pair_quote = UNSET
        else:
            market_pair_quote = LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuote.from_dict(_market_pair_quote)




        liquidation_map_latest_results_object_market_pair_type_0 = cls(
            category=category,
            exchange=exchange,
            market_id=market_id,
            market_pair=market_pair,
            market_pair_base=market_pair_base,
            market_pair_quote=market_pair_quote,
        )


        liquidation_map_latest_results_object_market_pair_type_0.additional_properties = d
        return liquidation_map_latest_results_object_market_pair_type_0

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

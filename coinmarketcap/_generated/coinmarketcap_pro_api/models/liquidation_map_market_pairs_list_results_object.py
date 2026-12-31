from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item import LiquidationMapMarketPairsListResultsObjectMarketPairsItem





T = TypeVar("T", bound="LiquidationMapMarketPairsListResultsObject")



@_attrs_define
class LiquidationMapMarketPairsListResultsObject:
    """ Results of your query returned as an object.

        Example:
            {'market_pairs': [{'category': 'perpetual', 'method': 'exact', 'exchange': {'exchange_id': 8112,
                'exchange_name': 'Hyperliquid', 'exchange_slug': 'hyperliquid'}, 'market_id': 1351165, 'market_pair':
                'BTC/USDC', 'market_pair_base': {'currency_id': 1, 'currency_symbol': 'BTC', 'exchange_symbol': 'BTC',
                'currency_type': 'cryptocurrency'}, 'market_pair_quote': {'currency_id': 3408, 'currency_symbol': 'USDC',
                'exchange_symbol': 'USDC', 'currency_type': 'cryptocurrency'}, 'first_historical_data':
                '2026-08-25T15:50:34.778Z'}, {'category': 'perpetual', 'method': 'exact', 'exchange': {'exchange_id': 8112,
                'exchange_name': 'Hyperliquid', 'exchange_slug': 'hyperliquid'}, 'market_id': 1351282, 'market_pair':
                'ETH/USDC', 'market_pair_base': {'currency_id': 1027, 'currency_symbol': 'ETH', 'exchange_symbol': 'ETH',
                'currency_type': 'cryptocurrency'}, 'market_pair_quote': {'currency_id': 3408, 'currency_symbol': 'USDC',
                'exchange_symbol': 'USDC', 'currency_type': 'cryptocurrency'}, 'first_historical_data':
                '2026-08-25T15:50:34.101Z'}], 'total_size': 177, 'has_more': True}

        Attributes:
            market_pairs (list[LiquidationMapMarketPairsListResultsObjectMarketPairsItem] | Unset): One object per market.
            total_size (int | Unset): Total number of matching markets across all pages.
            has_more (bool | Unset): `true` if more records exist beyond this page, else `false`.
     """

    market_pairs: list[LiquidationMapMarketPairsListResultsObjectMarketPairsItem] | Unset = UNSET
    total_size: int | Unset = UNSET
    has_more: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item import LiquidationMapMarketPairsListResultsObjectMarketPairsItem
        market_pairs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.market_pairs, Unset):
            market_pairs = []
            for market_pairs_item_data in self.market_pairs:
                market_pairs_item = market_pairs_item_data.to_dict()
                market_pairs.append(market_pairs_item)



        total_size = self.total_size

        has_more = self.has_more


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if market_pairs is not UNSET:
            field_dict["market_pairs"] = market_pairs
        if total_size is not UNSET:
            field_dict["total_size"] = total_size
        if has_more is not UNSET:
            field_dict["has_more"] = has_more

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.liquidation_map_market_pairs_list_results_object_market_pairs_item import LiquidationMapMarketPairsListResultsObjectMarketPairsItem
        d = dict(src_dict)
        _market_pairs = d.pop("market_pairs", UNSET)
        market_pairs: list[LiquidationMapMarketPairsListResultsObjectMarketPairsItem] | Unset = UNSET
        if _market_pairs is not UNSET:
            market_pairs = []
            for market_pairs_item_data in _market_pairs:
                market_pairs_item = LiquidationMapMarketPairsListResultsObjectMarketPairsItem.from_dict(market_pairs_item_data)



                market_pairs.append(market_pairs_item)


        total_size = d.pop("total_size", UNSET)

        has_more = d.pop("has_more", UNSET)

        liquidation_map_market_pairs_list_results_object = cls(
            market_pairs=market_pairs,
            total_size=total_size,
            has_more=has_more,
        )


        liquidation_map_market_pairs_list_results_object.additional_properties = d
        return liquidation_map_market_pairs_list_results_object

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

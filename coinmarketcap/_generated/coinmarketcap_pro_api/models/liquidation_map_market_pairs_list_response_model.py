from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.api_status_object import APIStatusObject
  from ..models.liquidation_map_market_pairs_list_results_object import LiquidationMapMarketPairsListResultsObject





T = TypeVar("T", bound="LiquidationMapMarketPairsListResponseModel")



@_attrs_define
class LiquidationMapMarketPairsListResponseModel:
    """ 
        Attributes:
            data (LiquidationMapMarketPairsListResultsObject): Results of your query returned as an object. Example:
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
                '2026-08-25T15:50:34.101Z'}], 'total_size': 177, 'has_more': True}.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: LiquidationMapMarketPairsListResultsObject
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.liquidation_map_market_pairs_list_results_object import LiquidationMapMarketPairsListResultsObject
        data = self.data.to_dict()

        status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
        })
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_status_object import APIStatusObject
        from ..models.liquidation_map_market_pairs_list_results_object import LiquidationMapMarketPairsListResultsObject
        d = dict(src_dict)
        data = LiquidationMapMarketPairsListResultsObject.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        liquidation_map_market_pairs_list_response_model = cls(
            data=data,
            status=status,
        )


        liquidation_map_market_pairs_list_response_model.additional_properties = d
        return liquidation_map_market_pairs_list_response_model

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

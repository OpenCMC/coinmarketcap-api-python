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
  from ..models.liquidation_map_latest_results_object import LiquidationMapLatestResultsObject





T = TypeVar("T", bound="LiquidationMapLatestResponseModel")



@_attrs_define
class LiquidationMapLatestResponseModel:
    """ 
        Attributes:
            data (LiquidationMapLatestResultsObject): Results of your query returned as an object. Example: {'symbol':
                'BTC', 'method': 'exact', 'currency': {'symbol': 'USD', 'crypto_id': 2781}, 'crypto_id': 1, 'crypto_name':
                'Bitcoin', 'crypto_slug': 'bitcoin', 'market_pair': None, 'num_market_pairs': 1, 'mark_price': 44747,
                'price_range_low': 35797.6, 'price_range_high': 53696.4, 'last_updated': '2026-12-17T02:39:19.989Z',
                'long_levels': [{'amount': 11512.68364, 'leverage': 76, 'price_low': 44700, 'price_high': 44750, 'amount_base':
                0.25728392, 'cumulative_amount': 11512.68364, 'cumulative_amount_base': 0.25728392, 'leverage_band': '50x-99x'},
                {'amount': 49802.72023, 'leverage': 70, 'price_low': 44650, 'price_high': 44700, 'amount_base': 1.11298456,
                'cumulative_amount': 61315.40387, 'cumulative_amount_base': 1.37026848, 'leverage_band': '50x-99x'}, {'amount':
                299817.42896, 'leverage': 65, 'price_low': 44600, 'price_high': 44650, 'amount_base': 6.70028,
                'cumulative_amount': 361132.83283, 'cumulative_amount_base': 8.07054848, 'leverage_band': '50x-99x'}],
                'short_levels': [{'amount': 43360.96723, 'leverage': 60, 'price_low': 44900, 'price_high': 44950, 'amount_base':
                0.96902512, 'cumulative_amount': 43360.96723, 'cumulative_amount_base': 0.96902512, 'leverage_band': '50x-99x'},
                {'amount': 131423.16005, 'leverage': 56, 'price_low': 44950, 'price_high': 45000, 'amount_base': 2.93702729,
                'cumulative_amount': 174784.12728, 'cumulative_amount_base': 3.90605241, 'leverage_band': '50x-99x'}, {'amount':
                1437.22388, 'leverage': 53, 'price_low': 45000, 'price_high': 45050, 'amount_base': 0.03211889,
                'cumulative_amount': 176221.35116, 'cumulative_amount_base': 3.9381713, 'leverage_band': '50x-99x'}],
                'amount_above_range': 582239722.07497, 'amount_above_range_base': 13011.81581056, 'amount_below_range':
                361764296.20035, 'amount_below_range_base': 8084.66033925}.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: LiquidationMapLatestResultsObject
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.liquidation_map_latest_results_object import LiquidationMapLatestResultsObject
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
        from ..models.liquidation_map_latest_results_object import LiquidationMapLatestResultsObject
        d = dict(src_dict)
        data = LiquidationMapLatestResultsObject.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        liquidation_map_latest_response_model = cls(
            data=data,
            status=status,
        )


        liquidation_map_latest_response_model.additional_properties = d
        return liquidation_map_latest_response_model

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

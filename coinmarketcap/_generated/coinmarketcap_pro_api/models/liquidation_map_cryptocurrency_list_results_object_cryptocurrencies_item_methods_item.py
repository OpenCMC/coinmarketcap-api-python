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






T = TypeVar("T", bound="LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem")



@_attrs_define
class LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem:
    """ 
        Attributes:
            method (str | Unset): Where the levels come from. `exact` is Hyperliquid. Example: exact.
            num_market_pairs (int | Unset): Number of markets of the coin with this method.
            first_historical_data (datetime.datetime | Unset): Time of the coin's first snapshot with this method.
     """

    method: str | Unset = UNSET
    num_market_pairs: int | Unset = UNSET
    first_historical_data: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        method = self.method

        num_market_pairs = self.num_market_pairs

        first_historical_data: str | Unset = UNSET
        if not isinstance(self.first_historical_data, Unset):
            first_historical_data = self.first_historical_data.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if method is not UNSET:
            field_dict["method"] = method
        if num_market_pairs is not UNSET:
            field_dict["num_market_pairs"] = num_market_pairs
        if first_historical_data is not UNSET:
            field_dict["first_historical_data"] = first_historical_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = d.pop("method", UNSET)

        num_market_pairs = d.pop("num_market_pairs", UNSET)

        _first_historical_data = d.pop("first_historical_data", UNSET)
        first_historical_data: datetime.datetime | Unset
        if isinstance(_first_historical_data,  Unset):
            first_historical_data = UNSET
        else:
            first_historical_data = isoparse(_first_historical_data)




        liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item_methods_item = cls(
            method=method,
            num_market_pairs=num_market_pairs,
            first_historical_data=first_historical_data,
        )


        liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item_methods_item.additional_properties = d
        return liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item_methods_item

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

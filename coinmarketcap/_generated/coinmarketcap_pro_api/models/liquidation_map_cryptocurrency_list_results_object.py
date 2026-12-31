from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item import LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem





T = TypeVar("T", bound="LiquidationMapCryptocurrencyListResultsObject")



@_attrs_define
class LiquidationMapCryptocurrencyListResultsObject:
    """ Results of your query returned as an object.

        Example:
            {'cryptocurrencies': [{'symbol': 'BTC', 'methods': [{'method': 'exact', 'num_market_pairs': 1,
                'first_historical_data': '2026-08-25T15:50:34.815Z'}], 'crypto_id': 1, 'crypto_name': 'Bitcoin', 'crypto_slug':
                'bitcoin', 'cmc_rank': 1, 'num_market_pairs': 1, 'first_historical_data': '2026-08-25T15:50:34.815Z'},
                {'symbol': 'ETH', 'methods': [{'method': 'exact', 'num_market_pairs': 1, 'first_historical_data':
                '2026-08-25T15:50:35.058Z'}], 'crypto_id': 1027, 'crypto_name': 'Ethereum', 'crypto_slug': 'ethereum',
                'cmc_rank': 2, 'num_market_pairs': 1, 'first_historical_data': '2026-08-25T15:50:35.058Z'}], 'total_size': 178,
                'has_more': True}

        Attributes:
            cryptocurrencies (list[LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem] | Unset): One object
                per cryptocurrency, sorted by `cmc_rank`. Unranked coins come last, sorted by `crypto_id`.
            total_size (int | Unset): Total number of matching cryptocurrencies across all pages. Example: 178.
            has_more (bool | Unset): `true` if more records exist beyond this page, else `false`. Example: True.
     """

    cryptocurrencies: list[LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem] | Unset = UNSET
    total_size: int | Unset = UNSET
    has_more: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item import LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem
        cryptocurrencies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cryptocurrencies, Unset):
            cryptocurrencies = []
            for cryptocurrencies_item_data in self.cryptocurrencies:
                cryptocurrencies_item = cryptocurrencies_item_data.to_dict()
                cryptocurrencies.append(cryptocurrencies_item)



        total_size = self.total_size

        has_more = self.has_more


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cryptocurrencies is not UNSET:
            field_dict["cryptocurrencies"] = cryptocurrencies
        if total_size is not UNSET:
            field_dict["total_size"] = total_size
        if has_more is not UNSET:
            field_dict["has_more"] = has_more

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item import LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem
        d = dict(src_dict)
        _cryptocurrencies = d.pop("cryptocurrencies", UNSET)
        cryptocurrencies: list[LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem] | Unset = UNSET
        if _cryptocurrencies is not UNSET:
            cryptocurrencies = []
            for cryptocurrencies_item_data in _cryptocurrencies:
                cryptocurrencies_item = LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem.from_dict(cryptocurrencies_item_data)



                cryptocurrencies.append(cryptocurrencies_item)


        total_size = d.pop("total_size", UNSET)

        has_more = d.pop("has_more", UNSET)

        liquidation_map_cryptocurrency_list_results_object = cls(
            cryptocurrencies=cryptocurrencies,
            total_size=total_size,
            has_more=has_more,
        )


        liquidation_map_cryptocurrency_list_results_object.additional_properties = d
        return liquidation_map_cryptocurrency_list_results_object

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

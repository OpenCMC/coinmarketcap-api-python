from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.cryptocurrency_listings_latest_quote_object_2 import CryptocurrencyListingsLatestQuoteObject2





T = TypeVar("T", bound="CryptocurrencyListingsLatestQuoteMap2")



@_attrs_define
class CryptocurrencyListingsLatestQuoteMap2:
    """ A map of market quotes in different currency conversions. The default map included is USD.

        Example:
            {'USD': {'price': 9283.92, 'volume_24h': 7155680000, 'volume_change_24h': -0.152774, 'percent_change_1h':
                -0.152774, 'percent_change_24h': 0.518894, 'percent_change_7d': 0.986573, 'market_cap': 158055024432,
                'market_cap_dominance': 51, 'fully_diluted_market_cap': 952835089431.14, 'last_updated':
                '2018-08-09T22:53:32.000Z'}}

     """

    additional_properties: dict[str, CryptocurrencyListingsLatestQuoteObject2] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cryptocurrency_listings_latest_quote_object_2 import CryptocurrencyListingsLatestQuoteObject2
        
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()


        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cryptocurrency_listings_latest_quote_object_2 import CryptocurrencyListingsLatestQuoteObject2
        d = dict(src_dict)
        cryptocurrency_listings_latest_quote_map_2 = cls(
        )


        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = CryptocurrencyListingsLatestQuoteObject2.from_dict(prop_dict)



            additional_properties[prop_name] = additional_property

        cryptocurrency_listings_latest_quote_map_2.additional_properties = additional_properties
        return cryptocurrency_listings_latest_quote_map_2

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> CryptocurrencyListingsLatestQuoteObject2:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: CryptocurrencyListingsLatestQuoteObject2) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

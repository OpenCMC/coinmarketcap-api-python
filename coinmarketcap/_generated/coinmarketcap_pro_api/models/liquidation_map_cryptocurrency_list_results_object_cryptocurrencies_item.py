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

if TYPE_CHECKING:
  from ..models.liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item_methods_item import LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem





T = TypeVar("T", bound="LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem")



@_attrs_define
class LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItem:
    """ 
        Attributes:
            symbol (str | Unset): Cryptocurrency symbol. Example: BTC.
            methods (list[LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem] | Unset): One entry
                per method the coin has.
            crypto_id (int | Unset): CoinMarketCap cryptocurrency ID. Example: 1.
            crypto_name (str | Unset): Cryptocurrency name. Example: Bitcoin.
            crypto_slug (str | Unset): Cryptocurrency slug. Example: bitcoin.
            cmc_rank (int | None | Unset): The coin's CoinMarketCap market-cap rank. `null` when the coin is unranked.
            num_market_pairs (int | Unset): Number of markets of the coin across the returned methods.
            first_historical_data (datetime.datetime | Unset): The earliest `first_historical_data` among the returned
                methods.
     """

    symbol: str | Unset = UNSET
    methods: list[LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem] | Unset = UNSET
    crypto_id: int | Unset = UNSET
    crypto_name: str | Unset = UNSET
    crypto_slug: str | Unset = UNSET
    cmc_rank: int | None | Unset = UNSET
    num_market_pairs: int | Unset = UNSET
    first_historical_data: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item_methods_item import LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem
        symbol = self.symbol

        methods: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.methods, Unset):
            methods = []
            for methods_item_data in self.methods:
                methods_item = methods_item_data.to_dict()
                methods.append(methods_item)



        crypto_id = self.crypto_id

        crypto_name = self.crypto_name

        crypto_slug = self.crypto_slug

        cmc_rank: int | None | Unset
        if isinstance(self.cmc_rank, Unset):
            cmc_rank = UNSET
        else:
            cmc_rank = self.cmc_rank

        num_market_pairs = self.num_market_pairs

        first_historical_data: str | Unset = UNSET
        if not isinstance(self.first_historical_data, Unset):
            first_historical_data = self.first_historical_data.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if methods is not UNSET:
            field_dict["methods"] = methods
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id
        if crypto_name is not UNSET:
            field_dict["crypto_name"] = crypto_name
        if crypto_slug is not UNSET:
            field_dict["crypto_slug"] = crypto_slug
        if cmc_rank is not UNSET:
            field_dict["cmc_rank"] = cmc_rank
        if num_market_pairs is not UNSET:
            field_dict["num_market_pairs"] = num_market_pairs
        if first_historical_data is not UNSET:
            field_dict["first_historical_data"] = first_historical_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item_methods_item import LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem
        d = dict(src_dict)
        symbol = d.pop("symbol", UNSET)

        _methods = d.pop("methods", UNSET)
        methods: list[LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem] | Unset = UNSET
        if _methods is not UNSET:
            methods = []
            for methods_item_data in _methods:
                methods_item = LiquidationMapCryptocurrencyListResultsObjectCryptocurrenciesItemMethodsItem.from_dict(methods_item_data)



                methods.append(methods_item)


        crypto_id = d.pop("crypto_id", UNSET)

        crypto_name = d.pop("crypto_name", UNSET)

        crypto_slug = d.pop("crypto_slug", UNSET)

        def _parse_cmc_rank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cmc_rank = _parse_cmc_rank(d.pop("cmc_rank", UNSET))


        num_market_pairs = d.pop("num_market_pairs", UNSET)

        _first_historical_data = d.pop("first_historical_data", UNSET)
        first_historical_data: datetime.datetime | Unset
        if isinstance(_first_historical_data,  Unset):
            first_historical_data = UNSET
        else:
            first_historical_data = isoparse(_first_historical_data)




        liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item = cls(
            symbol=symbol,
            methods=methods,
            crypto_id=crypto_id,
            crypto_name=crypto_name,
            crypto_slug=crypto_slug,
            cmc_rank=cmc_rank,
            num_market_pairs=num_market_pairs,
            first_historical_data=first_historical_data,
        )


        liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item.additional_properties = d
        return liquidation_map_cryptocurrency_list_results_object_cryptocurrencies_item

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

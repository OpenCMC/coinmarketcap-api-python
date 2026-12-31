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
  from ..models.liquidation_map_latest_results_object_currency import LiquidationMapLatestResultsObjectCurrency
  from ..models.liquidation_map_latest_results_object_market_pair_type_0 import LiquidationMapLatestResultsObjectMarketPairType0
  from ..models.liquidation_map_level_object import LiquidationMapLevelObject





T = TypeVar("T", bound="LiquidationMapLatestResultsObject")



@_attrs_define
class LiquidationMapLatestResultsObject:
    """ Results of your query returned as an object.

        Example:
            {'symbol': 'BTC', 'method': 'exact', 'currency': {'symbol': 'USD', 'crypto_id': 2781}, 'crypto_id': 1,
                'crypto_name': 'Bitcoin', 'crypto_slug': 'bitcoin', 'market_pair': None, 'num_market_pairs': 1, 'mark_price':
                44747, 'price_range_low': 35797.6, 'price_range_high': 53696.4, 'last_updated': '2026-12-17T02:39:19.989Z',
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
                361764296.20035, 'amount_below_range_base': 8084.66033925}

        Attributes:
            symbol (str | Unset): Cryptocurrency symbol. Example: BTC.
            method (None | str | Unset): Where the levels come from. `exact` is Hyperliquid. `null` when there are no
                liquidation levels.
            currency (LiquidationMapLatestResultsObjectCurrency | Unset): The currency of every price and amount, except the
                `*_base` amounts, which are in the coin.
            crypto_id (int | Unset): CoinMarketCap cryptocurrency ID. Example: 1.
            crypto_name (str | Unset): Cryptocurrency name. Example: Bitcoin.
            crypto_slug (str | Unset): Cryptocurrency slug. Example: bitcoin.
            market_pair (LiquidationMapLatestResultsObjectMarketPairType0 | None | Unset): The market when you pass
                `market_id`, else `null`.
            num_market_pairs (int | Unset): Number of markets added together. `1` with `market_id`, `0` when there are no
                levels.
            mark_price (float | None | Unset): The price the levels are measured against. For one market it is the market's
                mark price, for several markets the CoinMarketCap price of the coin.
            price_range_low (float | None | Unset): Lower end of the returned range. `null` with `price_range_percent=all`,
                or when there are no levels.
            price_range_high (float | None | Unset): Upper end of the returned range. `null` with `price_range_percent=all`,
                or when there are no levels.
            last_updated (datetime.datetime | None | Unset): Time of the snapshot. `null` when there are no levels.
            long_levels (list[LiquidationMapLevelObject] | Unset): Bands where long positions get liquidated, from the
                highest price down. Bands with no amount are left out.
            short_levels (list[LiquidationMapLevelObject] | Unset): Bands where short positions get liquidated, from the
                lowest price up. Bands with no amount are left out.
            amount_above_range (float | Unset): Total value of the levels above `price_range_high`, long and short. `0` with
                `price_range_percent=all`.
            amount_above_range_base (float | Unset): The same total in the coin.
            amount_below_range (float | Unset): Total value of the levels below `price_range_low`, long and short. `0` with
                `price_range_percent=all`.
            amount_below_range_base (float | Unset): The same total in the coin.
     """

    symbol: str | Unset = UNSET
    method: None | str | Unset = UNSET
    currency: LiquidationMapLatestResultsObjectCurrency | Unset = UNSET
    crypto_id: int | Unset = UNSET
    crypto_name: str | Unset = UNSET
    crypto_slug: str | Unset = UNSET
    market_pair: LiquidationMapLatestResultsObjectMarketPairType0 | None | Unset = UNSET
    num_market_pairs: int | Unset = UNSET
    mark_price: float | None | Unset = UNSET
    price_range_low: float | None | Unset = UNSET
    price_range_high: float | None | Unset = UNSET
    last_updated: datetime.datetime | None | Unset = UNSET
    long_levels: list[LiquidationMapLevelObject] | Unset = UNSET
    short_levels: list[LiquidationMapLevelObject] | Unset = UNSET
    amount_above_range: float | Unset = UNSET
    amount_above_range_base: float | Unset = UNSET
    amount_below_range: float | Unset = UNSET
    amount_below_range_base: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.liquidation_map_latest_results_object_currency import LiquidationMapLatestResultsObjectCurrency
        from ..models.liquidation_map_latest_results_object_market_pair_type_0 import LiquidationMapLatestResultsObjectMarketPairType0
        from ..models.liquidation_map_level_object import LiquidationMapLevelObject
        symbol = self.symbol

        method: None | str | Unset
        if isinstance(self.method, Unset):
            method = UNSET
        else:
            method = self.method

        currency: dict[str, Any] | Unset = UNSET
        if not isinstance(self.currency, Unset):
            currency = self.currency.to_dict()

        crypto_id = self.crypto_id

        crypto_name = self.crypto_name

        crypto_slug = self.crypto_slug

        market_pair: dict[str, Any] | None | Unset
        if isinstance(self.market_pair, Unset):
            market_pair = UNSET
        elif isinstance(self.market_pair, LiquidationMapLatestResultsObjectMarketPairType0):
            market_pair = self.market_pair.to_dict()
        else:
            market_pair = self.market_pair

        num_market_pairs = self.num_market_pairs

        mark_price: float | None | Unset
        if isinstance(self.mark_price, Unset):
            mark_price = UNSET
        else:
            mark_price = self.mark_price

        price_range_low: float | None | Unset
        if isinstance(self.price_range_low, Unset):
            price_range_low = UNSET
        else:
            price_range_low = self.price_range_low

        price_range_high: float | None | Unset
        if isinstance(self.price_range_high, Unset):
            price_range_high = UNSET
        else:
            price_range_high = self.price_range_high

        last_updated: None | str | Unset
        if isinstance(self.last_updated, Unset):
            last_updated = UNSET
        elif isinstance(self.last_updated, datetime.datetime):
            last_updated = self.last_updated.isoformat()
        else:
            last_updated = self.last_updated

        long_levels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.long_levels, Unset):
            long_levels = []
            for long_levels_item_data in self.long_levels:
                long_levels_item = long_levels_item_data.to_dict()
                long_levels.append(long_levels_item)



        short_levels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.short_levels, Unset):
            short_levels = []
            for short_levels_item_data in self.short_levels:
                short_levels_item = short_levels_item_data.to_dict()
                short_levels.append(short_levels_item)



        amount_above_range = self.amount_above_range

        amount_above_range_base = self.amount_above_range_base

        amount_below_range = self.amount_below_range

        amount_below_range_base = self.amount_below_range_base


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if method is not UNSET:
            field_dict["method"] = method
        if currency is not UNSET:
            field_dict["currency"] = currency
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id
        if crypto_name is not UNSET:
            field_dict["crypto_name"] = crypto_name
        if crypto_slug is not UNSET:
            field_dict["crypto_slug"] = crypto_slug
        if market_pair is not UNSET:
            field_dict["market_pair"] = market_pair
        if num_market_pairs is not UNSET:
            field_dict["num_market_pairs"] = num_market_pairs
        if mark_price is not UNSET:
            field_dict["mark_price"] = mark_price
        if price_range_low is not UNSET:
            field_dict["price_range_low"] = price_range_low
        if price_range_high is not UNSET:
            field_dict["price_range_high"] = price_range_high
        if last_updated is not UNSET:
            field_dict["last_updated"] = last_updated
        if long_levels is not UNSET:
            field_dict["long_levels"] = long_levels
        if short_levels is not UNSET:
            field_dict["short_levels"] = short_levels
        if amount_above_range is not UNSET:
            field_dict["amount_above_range"] = amount_above_range
        if amount_above_range_base is not UNSET:
            field_dict["amount_above_range_base"] = amount_above_range_base
        if amount_below_range is not UNSET:
            field_dict["amount_below_range"] = amount_below_range
        if amount_below_range_base is not UNSET:
            field_dict["amount_below_range_base"] = amount_below_range_base

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.liquidation_map_latest_results_object_currency import LiquidationMapLatestResultsObjectCurrency
        from ..models.liquidation_map_latest_results_object_market_pair_type_0 import LiquidationMapLatestResultsObjectMarketPairType0
        from ..models.liquidation_map_level_object import LiquidationMapLevelObject
        d = dict(src_dict)
        symbol = d.pop("symbol", UNSET)

        def _parse_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        method = _parse_method(d.pop("method", UNSET))


        _currency = d.pop("currency", UNSET)
        currency: LiquidationMapLatestResultsObjectCurrency | Unset
        if isinstance(_currency,  Unset):
            currency = UNSET
        else:
            currency = LiquidationMapLatestResultsObjectCurrency.from_dict(_currency)




        crypto_id = d.pop("crypto_id", UNSET)

        crypto_name = d.pop("crypto_name", UNSET)

        crypto_slug = d.pop("crypto_slug", UNSET)

        def _parse_market_pair(data: object) -> LiquidationMapLatestResultsObjectMarketPairType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                market_pair_type_0 = LiquidationMapLatestResultsObjectMarketPairType0.from_dict(data)



                return market_pair_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LiquidationMapLatestResultsObjectMarketPairType0 | None | Unset, data)

        market_pair = _parse_market_pair(d.pop("market_pair", UNSET))


        num_market_pairs = d.pop("num_market_pairs", UNSET)

        def _parse_mark_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mark_price = _parse_mark_price(d.pop("mark_price", UNSET))


        def _parse_price_range_low(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_range_low = _parse_price_range_low(d.pop("price_range_low", UNSET))


        def _parse_price_range_high(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_range_high = _parse_price_range_high(d.pop("price_range_high", UNSET))


        def _parse_last_updated(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_updated_type_0 = isoparse(data)



                return last_updated_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_updated = _parse_last_updated(d.pop("last_updated", UNSET))


        _long_levels = d.pop("long_levels", UNSET)
        long_levels: list[LiquidationMapLevelObject] | Unset = UNSET
        if _long_levels is not UNSET:
            long_levels = []
            for long_levels_item_data in _long_levels:
                long_levels_item = LiquidationMapLevelObject.from_dict(long_levels_item_data)



                long_levels.append(long_levels_item)


        _short_levels = d.pop("short_levels", UNSET)
        short_levels: list[LiquidationMapLevelObject] | Unset = UNSET
        if _short_levels is not UNSET:
            short_levels = []
            for short_levels_item_data in _short_levels:
                short_levels_item = LiquidationMapLevelObject.from_dict(short_levels_item_data)



                short_levels.append(short_levels_item)


        amount_above_range = d.pop("amount_above_range", UNSET)

        amount_above_range_base = d.pop("amount_above_range_base", UNSET)

        amount_below_range = d.pop("amount_below_range", UNSET)

        amount_below_range_base = d.pop("amount_below_range_base", UNSET)

        liquidation_map_latest_results_object = cls(
            symbol=symbol,
            method=method,
            currency=currency,
            crypto_id=crypto_id,
            crypto_name=crypto_name,
            crypto_slug=crypto_slug,
            market_pair=market_pair,
            num_market_pairs=num_market_pairs,
            mark_price=mark_price,
            price_range_low=price_range_low,
            price_range_high=price_range_high,
            last_updated=last_updated,
            long_levels=long_levels,
            short_levels=short_levels,
            amount_above_range=amount_above_range,
            amount_above_range_base=amount_above_range_base,
            amount_below_range=amount_below_range,
            amount_below_range_base=amount_below_range_base,
        )


        liquidation_map_latest_results_object.additional_properties = d
        return liquidation_map_latest_results_object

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

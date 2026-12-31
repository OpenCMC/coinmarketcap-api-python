from typing import Literal, cast

LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuoteCurrencyType = Literal['cryptocurrency', 'fiat']

LIQUIDATION_MAP_LATEST_RESULTS_OBJECT_MARKET_PAIR_TYPE_0_MARKET_PAIR_QUOTE_CURRENCY_TYPE_VALUES: set[LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuoteCurrencyType] = { 'cryptocurrency', 'fiat',  }

def check_liquidation_map_latest_results_object_market_pair_type_0_market_pair_quote_currency_type(value: str) -> LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuoteCurrencyType:
    if value in LIQUIDATION_MAP_LATEST_RESULTS_OBJECT_MARKET_PAIR_TYPE_0_MARKET_PAIR_QUOTE_CURRENCY_TYPE_VALUES:
        return cast(LiquidationMapLatestResultsObjectMarketPairType0MarketPairQuoteCurrencyType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIQUIDATION_MAP_LATEST_RESULTS_OBJECT_MARKET_PAIR_TYPE_0_MARKET_PAIR_QUOTE_CURRENCY_TYPE_VALUES!r}")

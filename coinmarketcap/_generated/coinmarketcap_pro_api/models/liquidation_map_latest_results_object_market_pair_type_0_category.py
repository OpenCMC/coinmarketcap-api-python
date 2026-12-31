from typing import Literal, cast

LiquidationMapLatestResultsObjectMarketPairType0Category = Literal['futures', 'perpetual']

LIQUIDATION_MAP_LATEST_RESULTS_OBJECT_MARKET_PAIR_TYPE_0_CATEGORY_VALUES: set[LiquidationMapLatestResultsObjectMarketPairType0Category] = { 'futures', 'perpetual',  }

def check_liquidation_map_latest_results_object_market_pair_type_0_category(value: str) -> LiquidationMapLatestResultsObjectMarketPairType0Category:
    if value in LIQUIDATION_MAP_LATEST_RESULTS_OBJECT_MARKET_PAIR_TYPE_0_CATEGORY_VALUES:
        return cast(LiquidationMapLatestResultsObjectMarketPairType0Category, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIQUIDATION_MAP_LATEST_RESULTS_OBJECT_MARKET_PAIR_TYPE_0_CATEGORY_VALUES!r}")

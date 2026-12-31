from typing import Literal, cast

LiquidationMapMarketPairsListResultsObjectMarketPairsItemCategory = Literal['futures', 'perpetual']

LIQUIDATION_MAP_MARKET_PAIRS_LIST_RESULTS_OBJECT_MARKET_PAIRS_ITEM_CATEGORY_VALUES: set[LiquidationMapMarketPairsListResultsObjectMarketPairsItemCategory] = { 'futures', 'perpetual',  }

def check_liquidation_map_market_pairs_list_results_object_market_pairs_item_category(value: str) -> LiquidationMapMarketPairsListResultsObjectMarketPairsItemCategory:
    if value in LIQUIDATION_MAP_MARKET_PAIRS_LIST_RESULTS_OBJECT_MARKET_PAIRS_ITEM_CATEGORY_VALUES:
        return cast(LiquidationMapMarketPairsListResultsObjectMarketPairsItemCategory, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIQUIDATION_MAP_MARKET_PAIRS_LIST_RESULTS_OBJECT_MARKET_PAIRS_ITEM_CATEGORY_VALUES!r}")

from typing import Literal, cast

GetV5DerivativesLiquidationsMapMarketPairsListMethod = Literal['all', 'exact']

GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_MARKET_PAIRS_LIST_METHOD_VALUES: set[GetV5DerivativesLiquidationsMapMarketPairsListMethod] = { 'all', 'exact',  }

def check_get_v5_derivatives_liquidations_map_market_pairs_list_method(value: str) -> GetV5DerivativesLiquidationsMapMarketPairsListMethod:
    if value in GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_MARKET_PAIRS_LIST_METHOD_VALUES:
        return cast(GetV5DerivativesLiquidationsMapMarketPairsListMethod, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_MARKET_PAIRS_LIST_METHOD_VALUES!r}")

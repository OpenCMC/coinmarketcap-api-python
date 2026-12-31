from typing import Literal, cast

GetV5DerivativesLiquidationsMapCryptocurrencyListMethod = Literal['all', 'exact']

GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_CRYPTOCURRENCY_LIST_METHOD_VALUES: set[GetV5DerivativesLiquidationsMapCryptocurrencyListMethod] = { 'all', 'exact',  }

def check_get_v5_derivatives_liquidations_map_cryptocurrency_list_method(value: str) -> GetV5DerivativesLiquidationsMapCryptocurrencyListMethod:
    if value in GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_CRYPTOCURRENCY_LIST_METHOD_VALUES:
        return cast(GetV5DerivativesLiquidationsMapCryptocurrencyListMethod, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_CRYPTOCURRENCY_LIST_METHOD_VALUES!r}")

from typing import Literal, cast

GetV5DerivativesLiquidationsMapLatestMethod = Literal['exact']

GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_LATEST_METHOD_VALUES: set[GetV5DerivativesLiquidationsMapLatestMethod] = { 'exact',  }

def check_get_v5_derivatives_liquidations_map_latest_method(value: str) -> GetV5DerivativesLiquidationsMapLatestMethod:
    if value in GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_LATEST_METHOD_VALUES:
        return cast(GetV5DerivativesLiquidationsMapLatestMethod, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_V5_DERIVATIVES_LIQUIDATIONS_MAP_LATEST_METHOD_VALUES!r}")

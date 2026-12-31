from typing import Literal, cast

GetV5CryptocurrencyTokenUnlocksScheduleInterval = Literal['1d', '1w']

GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_SCHEDULE_INTERVAL_VALUES: set[GetV5CryptocurrencyTokenUnlocksScheduleInterval] = { '1d', '1w',  }

def check_get_v5_cryptocurrency_token_unlocks_schedule_interval(value: str) -> GetV5CryptocurrencyTokenUnlocksScheduleInterval:
    if value in GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_SCHEDULE_INTERVAL_VALUES:
        return cast(GetV5CryptocurrencyTokenUnlocksScheduleInterval, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_SCHEDULE_INTERVAL_VALUES!r}")

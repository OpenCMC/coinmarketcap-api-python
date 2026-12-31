from typing import Literal, cast

GetV5CryptocurrencyTokenUnlocksEventsType = Literal['past', 'upcoming']

GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_EVENTS_TYPE_VALUES: set[GetV5CryptocurrencyTokenUnlocksEventsType] = { 'past', 'upcoming',  }

def check_get_v5_cryptocurrency_token_unlocks_events_type(value: str) -> GetV5CryptocurrencyTokenUnlocksEventsType:
    if value in GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_EVENTS_TYPE_VALUES:
        return cast(GetV5CryptocurrencyTokenUnlocksEventsType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_EVENTS_TYPE_VALUES!r}")

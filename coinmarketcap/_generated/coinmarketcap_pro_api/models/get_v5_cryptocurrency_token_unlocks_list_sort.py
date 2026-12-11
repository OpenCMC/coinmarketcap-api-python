from typing import Literal, cast

GetV5CryptocurrencyTokenUnlocksListSort = Literal['cmc_rank', 'next_unlock_amount_percentage', 'next_unlock_date', 'unlocked_percentage']

GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_LIST_SORT_VALUES: set[GetV5CryptocurrencyTokenUnlocksListSort] = { 'cmc_rank', 'next_unlock_amount_percentage', 'next_unlock_date', 'unlocked_percentage',  }

def check_get_v5_cryptocurrency_token_unlocks_list_sort(value: str) -> GetV5CryptocurrencyTokenUnlocksListSort:
    if value in GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_LIST_SORT_VALUES:
        return cast(GetV5CryptocurrencyTokenUnlocksListSort, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_LIST_SORT_VALUES!r}")

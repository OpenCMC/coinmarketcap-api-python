from typing import Literal, cast

GetV5CryptocurrencyTokenUnlocksListSortDir = Literal['asc', 'desc']

GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_LIST_SORT_DIR_VALUES: set[GetV5CryptocurrencyTokenUnlocksListSortDir] = { 'asc', 'desc',  }

def check_get_v5_cryptocurrency_token_unlocks_list_sort_dir(value: str) -> GetV5CryptocurrencyTokenUnlocksListSortDir:
    if value in GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_LIST_SORT_DIR_VALUES:
        return cast(GetV5CryptocurrencyTokenUnlocksListSortDir, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_V5_CRYPTOCURRENCY_TOKEN_UNLOCKS_LIST_SORT_DIR_VALUES!r}")

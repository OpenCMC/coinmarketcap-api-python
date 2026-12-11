from typing import Literal, cast

TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItemVestingType = Literal['cliff', 'deflationary', 'inflationary', 'linear', 'non_linear', 'tge']

TOKEN_UNLOCKS_CRYPTOCURRENCY_OBJECT_NEXT_UNLOCK_TYPE_0_ALLOCATIONS_ITEM_VESTING_TYPE_VALUES: set[TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItemVestingType] = { 'cliff', 'deflationary', 'inflationary', 'linear', 'non_linear', 'tge',  }

def check_token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item_vesting_type(value: str) -> TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItemVestingType:
    if value in TOKEN_UNLOCKS_CRYPTOCURRENCY_OBJECT_NEXT_UNLOCK_TYPE_0_ALLOCATIONS_ITEM_VESTING_TYPE_VALUES:
        return cast(TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItemVestingType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TOKEN_UNLOCKS_CRYPTOCURRENCY_OBJECT_NEXT_UNLOCK_TYPE_0_ALLOCATIONS_ITEM_VESTING_TYPE_VALUES!r}")

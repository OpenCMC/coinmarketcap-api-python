from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.token_unlocks_cryptocurrency_object_next_unlock_type_0 import TokenUnlocksCryptocurrencyObjectNextUnlockType0
  from ..models.token_unlocks_cryptocurrency_object_quotes_item import TokenUnlocksCryptocurrencyObjectQuotesItem





T = TypeVar("T", bound="TokenUnlocksCryptocurrencyObject")



@_attrs_define
class TokenUnlocksCryptocurrencyObject:
    """ One cryptocurrency's token unlock state.

        Attributes:
            crypto_id (int | Unset): CoinMarketCap cryptocurrency ID. Example: 11841.
            name (str | Unset): Cryptocurrency name. Example: Arbitrum.
            symbol (str | Unset): Cryptocurrency symbol. Example: ARB.
            slug (str | Unset): Cryptocurrency slug. Example: arbitrum.
            cmc_rank (int | None | Unset): The coin's CoinMarketCap market-cap rank. `null` when the coin is unranked.
            max_supply (float | None | Unset): Max supply, the base for every `*_percentage` field. `null` when the supply
                has no cap.
            infinite_supply (bool | Unset): `true` when the coin's supply has no cap.
            total_supply (float | Unset): Total supply.
            circulating_supply (float | Unset): Circulating supply verified by CoinMarketCap.
            self_reported_circulating_supply (float | None | Unset): Circulating supply reported by the project. `null` if
                the project hasn't reported one.
            unlocked_amount (float | Unset): Tokens unlocked to date under the schedule. This is the Unlocked Circulating
                Supply (UCS) shown on the coin page.
            locked_amount (float | Unset): Tokens still locked under the schedule.
            untracked_amount (float | Unset): Part of the max supply that the schedule doesn't cover: max supply minus
                `unlocked_amount` and `locked_amount`.
            unlocked_percentage (float | Unset): `unlocked_amount` as percentage points of max supply (`41.8721` means
                41.8721%).
            locked_percentage (float | Unset): `locked_amount` as percentage points of max supply.
            untracked_percentage (float | Unset): `untracked_amount` as percentage points of max supply.
            self_reported (bool | Unset): `true` when the project supplied the unlock schedule itself.
            schedule_last_updated (datetime.datetime | Unset): When CoinMarketCap last updated this coin's unlock schedule.
                For the time of the price, see `quotes[].last_updated`.
            next_unlock (None | TokenUnlocksCryptocurrencyObjectNextUnlockType0 | Unset): The coin's next unlock. Unless
                `include_small_unlocks=true`, it is the next unlock that isn't small. `null` when there is none, for example
                after vesting has finished.
            quotes (list[TokenUnlocksCryptocurrencyObjectQuotesItem] | Unset): One entry per requested convert currency.
     """

    crypto_id: int | Unset = UNSET
    name: str | Unset = UNSET
    symbol: str | Unset = UNSET
    slug: str | Unset = UNSET
    cmc_rank: int | None | Unset = UNSET
    max_supply: float | None | Unset = UNSET
    infinite_supply: bool | Unset = UNSET
    total_supply: float | Unset = UNSET
    circulating_supply: float | Unset = UNSET
    self_reported_circulating_supply: float | None | Unset = UNSET
    unlocked_amount: float | Unset = UNSET
    locked_amount: float | Unset = UNSET
    untracked_amount: float | Unset = UNSET
    unlocked_percentage: float | Unset = UNSET
    locked_percentage: float | Unset = UNSET
    untracked_percentage: float | Unset = UNSET
    self_reported: bool | Unset = UNSET
    schedule_last_updated: datetime.datetime | Unset = UNSET
    next_unlock: None | TokenUnlocksCryptocurrencyObjectNextUnlockType0 | Unset = UNSET
    quotes: list[TokenUnlocksCryptocurrencyObjectQuotesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.token_unlocks_cryptocurrency_object_next_unlock_type_0 import TokenUnlocksCryptocurrencyObjectNextUnlockType0
        from ..models.token_unlocks_cryptocurrency_object_quotes_item import TokenUnlocksCryptocurrencyObjectQuotesItem
        crypto_id = self.crypto_id

        name = self.name

        symbol = self.symbol

        slug = self.slug

        cmc_rank: int | None | Unset
        if isinstance(self.cmc_rank, Unset):
            cmc_rank = UNSET
        else:
            cmc_rank = self.cmc_rank

        max_supply: float | None | Unset
        if isinstance(self.max_supply, Unset):
            max_supply = UNSET
        else:
            max_supply = self.max_supply

        infinite_supply = self.infinite_supply

        total_supply = self.total_supply

        circulating_supply = self.circulating_supply

        self_reported_circulating_supply: float | None | Unset
        if isinstance(self.self_reported_circulating_supply, Unset):
            self_reported_circulating_supply = UNSET
        else:
            self_reported_circulating_supply = self.self_reported_circulating_supply

        unlocked_amount = self.unlocked_amount

        locked_amount = self.locked_amount

        untracked_amount = self.untracked_amount

        unlocked_percentage = self.unlocked_percentage

        locked_percentage = self.locked_percentage

        untracked_percentage = self.untracked_percentage

        self_reported = self.self_reported

        schedule_last_updated: str | Unset = UNSET
        if not isinstance(self.schedule_last_updated, Unset):
            schedule_last_updated = self.schedule_last_updated.isoformat()

        next_unlock: dict[str, Any] | None | Unset
        if isinstance(self.next_unlock, Unset):
            next_unlock = UNSET
        elif isinstance(self.next_unlock, TokenUnlocksCryptocurrencyObjectNextUnlockType0):
            next_unlock = self.next_unlock.to_dict()
        else:
            next_unlock = self.next_unlock

        quotes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quotes, Unset):
            quotes = []
            for quotes_item_data in self.quotes:
                quotes_item = quotes_item_data.to_dict()
                quotes.append(quotes_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id
        if name is not UNSET:
            field_dict["name"] = name
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if slug is not UNSET:
            field_dict["slug"] = slug
        if cmc_rank is not UNSET:
            field_dict["cmc_rank"] = cmc_rank
        if max_supply is not UNSET:
            field_dict["max_supply"] = max_supply
        if infinite_supply is not UNSET:
            field_dict["infinite_supply"] = infinite_supply
        if total_supply is not UNSET:
            field_dict["total_supply"] = total_supply
        if circulating_supply is not UNSET:
            field_dict["circulating_supply"] = circulating_supply
        if self_reported_circulating_supply is not UNSET:
            field_dict["self_reported_circulating_supply"] = self_reported_circulating_supply
        if unlocked_amount is not UNSET:
            field_dict["unlocked_amount"] = unlocked_amount
        if locked_amount is not UNSET:
            field_dict["locked_amount"] = locked_amount
        if untracked_amount is not UNSET:
            field_dict["untracked_amount"] = untracked_amount
        if unlocked_percentage is not UNSET:
            field_dict["unlocked_percentage"] = unlocked_percentage
        if locked_percentage is not UNSET:
            field_dict["locked_percentage"] = locked_percentage
        if untracked_percentage is not UNSET:
            field_dict["untracked_percentage"] = untracked_percentage
        if self_reported is not UNSET:
            field_dict["self_reported"] = self_reported
        if schedule_last_updated is not UNSET:
            field_dict["schedule_last_updated"] = schedule_last_updated
        if next_unlock is not UNSET:
            field_dict["next_unlock"] = next_unlock
        if quotes is not UNSET:
            field_dict["quotes"] = quotes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_unlocks_cryptocurrency_object_next_unlock_type_0 import TokenUnlocksCryptocurrencyObjectNextUnlockType0
        from ..models.token_unlocks_cryptocurrency_object_quotes_item import TokenUnlocksCryptocurrencyObjectQuotesItem
        d = dict(src_dict)
        crypto_id = d.pop("crypto_id", UNSET)

        name = d.pop("name", UNSET)

        symbol = d.pop("symbol", UNSET)

        slug = d.pop("slug", UNSET)

        def _parse_cmc_rank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cmc_rank = _parse_cmc_rank(d.pop("cmc_rank", UNSET))


        def _parse_max_supply(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_supply = _parse_max_supply(d.pop("max_supply", UNSET))


        infinite_supply = d.pop("infinite_supply", UNSET)

        total_supply = d.pop("total_supply", UNSET)

        circulating_supply = d.pop("circulating_supply", UNSET)

        def _parse_self_reported_circulating_supply(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        self_reported_circulating_supply = _parse_self_reported_circulating_supply(d.pop("self_reported_circulating_supply", UNSET))


        unlocked_amount = d.pop("unlocked_amount", UNSET)

        locked_amount = d.pop("locked_amount", UNSET)

        untracked_amount = d.pop("untracked_amount", UNSET)

        unlocked_percentage = d.pop("unlocked_percentage", UNSET)

        locked_percentage = d.pop("locked_percentage", UNSET)

        untracked_percentage = d.pop("untracked_percentage", UNSET)

        self_reported = d.pop("self_reported", UNSET)

        _schedule_last_updated = d.pop("schedule_last_updated", UNSET)
        schedule_last_updated: datetime.datetime | Unset
        if isinstance(_schedule_last_updated,  Unset):
            schedule_last_updated = UNSET
        else:
            schedule_last_updated = isoparse(_schedule_last_updated)




        def _parse_next_unlock(data: object) -> None | TokenUnlocksCryptocurrencyObjectNextUnlockType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                next_unlock_type_0 = TokenUnlocksCryptocurrencyObjectNextUnlockType0.from_dict(data)



                return next_unlock_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TokenUnlocksCryptocurrencyObjectNextUnlockType0 | Unset, data)

        next_unlock = _parse_next_unlock(d.pop("next_unlock", UNSET))


        _quotes = d.pop("quotes", UNSET)
        quotes: list[TokenUnlocksCryptocurrencyObjectQuotesItem] | Unset = UNSET
        if _quotes is not UNSET:
            quotes = []
            for quotes_item_data in _quotes:
                quotes_item = TokenUnlocksCryptocurrencyObjectQuotesItem.from_dict(quotes_item_data)



                quotes.append(quotes_item)


        token_unlocks_cryptocurrency_object = cls(
            crypto_id=crypto_id,
            name=name,
            symbol=symbol,
            slug=slug,
            cmc_rank=cmc_rank,
            max_supply=max_supply,
            infinite_supply=infinite_supply,
            total_supply=total_supply,
            circulating_supply=circulating_supply,
            self_reported_circulating_supply=self_reported_circulating_supply,
            unlocked_amount=unlocked_amount,
            locked_amount=locked_amount,
            untracked_amount=untracked_amount,
            unlocked_percentage=unlocked_percentage,
            locked_percentage=locked_percentage,
            untracked_percentage=untracked_percentage,
            self_reported=self_reported,
            schedule_last_updated=schedule_last_updated,
            next_unlock=next_unlock,
            quotes=quotes,
        )


        token_unlocks_cryptocurrency_object.additional_properties = d
        return token_unlocks_cryptocurrency_object

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

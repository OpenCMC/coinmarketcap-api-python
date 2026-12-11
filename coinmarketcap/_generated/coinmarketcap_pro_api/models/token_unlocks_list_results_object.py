from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.token_unlocks_cryptocurrency_object import TokenUnlocksCryptocurrencyObject





T = TypeVar("T", bound="TokenUnlocksListResultsObject")



@_attrs_define
class TokenUnlocksListResultsObject:
    """ Results of your query returned as an object.

        Example:
            {'cryptocurrencies': [{'crypto_id': 37456, 'name': 'OpenLedger', 'symbol': 'OPEN', 'slug': 'openledger',
                'cmc_rank': 315, 'max_supply': 1000000000, 'infinite_supply': False, 'total_supply': 1000000000,
                'circulating_supply': 1000000000, 'self_reported_circulating_supply': None, 'unlocked_amount':
                418721460.4462559, 'locked_amount': 581278539.5537441, 'untracked_amount': 0, 'unlocked_percentage': 41.8721,
                'locked_percentage': 58.1279, 'untracked_percentage': 0, 'self_reported': True, 'schedule_last_updated':
                '2026-12-08T09:56:32.116Z', 'next_unlock': {'date': '2026-12-08T13:00:00.000Z', 'amount': 18992783.44653219,
                'amount_percentage': 1.8993, 'is_small_unlock': False, 'allocations': [{'allocation_name': 'Community',
                'vesting_type': 'linear', 'amount': 7906133.55319149}, {'allocation_name': 'Team/Advisors/Contractors',
                'vesting_type': 'linear', 'amount': 3642857.14285714}, {'allocation_name': 'Ecosystem incentives',
                'vesting_type': 'linear', 'amount': 1702127.65957447}, {'allocation_name': 'Private Sale investor',
                'vesting_type': 'linear', 'amount': 5741665.09090909}]}, 'quotes': [{'crypto_id': 2781, 'symbol': 'USD',
                'price': 0.06364857686116875, 'unlocked_market_cap': 26651025.05863435, 'next_unlock_value': 1208863.63700414,
                'last_updated': '2026-12-08T10:13:12.052Z'}]}, {'crypto_id': 29370, 'name': 'Ta-da', 'symbol': 'TADA', 'slug':
                'ta-da', 'cmc_rank': 2302, 'max_supply': 1000000000, 'infinite_supply': False, 'total_supply': 1000000000,
                'circulating_supply': 694966365, 'self_reported_circulating_supply': 48930000, 'unlocked_amount':
                758765659.838275, 'locked_amount': 241232040.16172495, 'untracked_amount': 2300.00000005, 'unlocked_percentage':
                75.8766, 'locked_percentage': 24.1232, 'untracked_percentage': 0.0002, 'self_reported': True,
                'schedule_last_updated': '2026-12-08T09:56:29.606Z', 'next_unlock': {'date': '2026-12-09T00:00:00.000Z',
                'amount': 17037204.98652291, 'amount_percentage': 1.7037, 'is_small_unlock': False, 'allocations':
                [{'allocation_name': 'Team', 'vesting_type': 'linear', 'amount': 3207226.41509434}, {'allocation_name': 'Private
                Sale', 'vesting_type': 'linear', 'amount': 7856250}, {'allocation_name': 'Seed', 'vesting_type': 'linear',
                'amount': 4545000}, {'allocation_name': 'Advisors', 'vesting_type': 'linear', 'amount': 1428728.57142857}]},
                'quotes': [{'crypto_id': 2781, 'symbol': 'USD', 'price': 7.9628294732476e-05, 'unlocked_market_cap':
                60419.21559448, 'next_unlock_value': 1356.64358008, 'last_updated': '2026-12-08T10:13:06.031Z'}]}],
                'total_size': 264, 'has_more': True}

        Attributes:
            cryptocurrencies (list[TokenUnlocksCryptocurrencyObject] | Unset): One object per cryptocurrency, ordered by
                `sort` / `sort_dir`.
            total_size (int | Unset): Total number of matching cryptocurrencies across all pages. Example: 264.
            has_more (bool | Unset): `true` if more records exist beyond this page, else `false`. Example: True.
     """

    cryptocurrencies: list[TokenUnlocksCryptocurrencyObject] | Unset = UNSET
    total_size: int | Unset = UNSET
    has_more: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.token_unlocks_cryptocurrency_object import TokenUnlocksCryptocurrencyObject
        cryptocurrencies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cryptocurrencies, Unset):
            cryptocurrencies = []
            for cryptocurrencies_item_data in self.cryptocurrencies:
                cryptocurrencies_item = cryptocurrencies_item_data.to_dict()
                cryptocurrencies.append(cryptocurrencies_item)



        total_size = self.total_size

        has_more = self.has_more


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cryptocurrencies is not UNSET:
            field_dict["cryptocurrencies"] = cryptocurrencies
        if total_size is not UNSET:
            field_dict["total_size"] = total_size
        if has_more is not UNSET:
            field_dict["has_more"] = has_more

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_unlocks_cryptocurrency_object import TokenUnlocksCryptocurrencyObject
        d = dict(src_dict)
        _cryptocurrencies = d.pop("cryptocurrencies", UNSET)
        cryptocurrencies: list[TokenUnlocksCryptocurrencyObject] | Unset = UNSET
        if _cryptocurrencies is not UNSET:
            cryptocurrencies = []
            for cryptocurrencies_item_data in _cryptocurrencies:
                cryptocurrencies_item = TokenUnlocksCryptocurrencyObject.from_dict(cryptocurrencies_item_data)



                cryptocurrencies.append(cryptocurrencies_item)


        total_size = d.pop("total_size", UNSET)

        has_more = d.pop("has_more", UNSET)

        token_unlocks_list_results_object = cls(
            cryptocurrencies=cryptocurrencies,
            total_size=total_size,
            has_more=has_more,
        )


        token_unlocks_list_results_object.additional_properties = d
        return token_unlocks_list_results_object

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

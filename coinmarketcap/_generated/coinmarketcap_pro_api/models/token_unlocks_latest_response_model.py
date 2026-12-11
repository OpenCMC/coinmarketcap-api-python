from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.api_status_object import APIStatusObject
  from ..models.token_unlocks_latest_results_object import TokenUnlocksLatestResultsObject





T = TypeVar("T", bound="TokenUnlocksLatestResponseModel")



@_attrs_define
class TokenUnlocksLatestResponseModel:
    """ 
        Attributes:
            data (TokenUnlocksLatestResultsObject): Results of your query returned as an object. Example:
                {'cryptocurrencies': [{'crypto_id': 11841, 'name': 'Arbitrum', 'symbol': 'ARB', 'slug': 'arbitrum', 'cmc_rank':
                61, 'max_supply': 10000000000, 'infinite_supply': False, 'total_supply': 9999998977.630224,
                'circulating_supply': 6997670388, 'self_reported_circulating_supply': None, 'unlocked_amount': 9659761265.37987,
                'locked_amount': 340238734.6201296, 'untracked_amount': 4e-07, 'unlocked_percentage': 96.5976,
                'locked_percentage': 3.4024, 'untracked_percentage': 0, 'self_reported': True, 'schedule_last_updated':
                '2026-12-08T09:56:27.537Z', 'next_unlock': None, 'quotes': [{'crypto_id': 2781, 'symbol': 'USD', 'price':
                0.10581891585557869, 'unlocked_market_cap': 1022185464.5262108, 'next_unlock_value': None, 'last_updated':
                '2026-12-08T10:13:06.046Z'}]}, {'crypto_id': 20947, 'name': 'Sui', 'symbol': 'SUI', 'slug': 'sui', 'cmc_rank':
                27, 'max_supply': 10000000000, 'infinite_supply': False, 'total_supply': 10000000000, 'circulating_supply':
                4159640598.620363, 'self_reported_circulating_supply': 4139043544.13, 'unlocked_amount': 4159640598.6666665,
                'locked_amount': 5840359401.333333, 'untracked_amount': 5e-07, 'unlocked_percentage': 41.5964,
                'locked_percentage': 58.4036, 'untracked_percentage': 0, 'self_reported': True, 'schedule_last_updated':
                '2026-12-08T09:56:28.470Z', 'next_unlock': {'date': '2030-06-01T00:00:00.000Z', 'amount': 5217206744,
                'amount_percentage': 52.1721, 'is_small_unlock': False, 'allocations': [{'allocation_name': 'Allocated Release
                after 2030', 'vesting_type': 'cliff', 'amount': 5217206744}]}, 'quotes': [{'crypto_id': 2781, 'symbol': 'USD',
                'price': 0.5982203304073018, 'unlocked_market_cap': 2488381573.31, 'next_unlock_value': 3121039142.198883,
                'last_updated': '2026-12-08T10:13:12.038Z'}]}]}.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: TokenUnlocksLatestResultsObject
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.token_unlocks_latest_results_object import TokenUnlocksLatestResultsObject
        data = self.data.to_dict()

        status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
        })
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_status_object import APIStatusObject
        from ..models.token_unlocks_latest_results_object import TokenUnlocksLatestResultsObject
        d = dict(src_dict)
        data = TokenUnlocksLatestResultsObject.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        token_unlocks_latest_response_model = cls(
            data=data,
            status=status,
        )


        token_unlocks_latest_response_model.additional_properties = d
        return token_unlocks_latest_response_model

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

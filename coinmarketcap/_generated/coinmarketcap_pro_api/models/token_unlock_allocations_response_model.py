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
  from ..models.token_unlock_allocations_results_object import TokenUnlockAllocationsResultsObject





T = TypeVar("T", bound="TokenUnlockAllocationsResponseModel")



@_attrs_define
class TokenUnlockAllocationsResponseModel:
    """ 
        Attributes:
            data (TokenUnlockAllocationsResultsObject): Results of your query returned as an object. Example:
                {'cryptocurrencies': [{'crypto_id': 11841, 'name': 'Arbitrum', 'symbol': 'ARB', 'slug': 'arbitrum',
                'max_supply': 10000000000, 'schedule_last_updated': '2026-12-08T09:56:27.537Z', 'allocations':
                [{'allocation_name': 'Investors', 'total_amount': 1753992622, 'total_percentage': 17.5399, 'unlocked_amount':
                1644368083.1666665, 'unlocked_percentage': 16.4437, 'unlock_progress': 93.75}, {'allocation_name': 'Team /
                future team / advisors', 'total_amount': 2693961299, 'total_percentage': 26.9396, 'unlocked_amount':
                2525588717.8333335, 'unlocked_percentage': 25.2559, 'unlock_progress': 93.75}, {'allocation_name': 'Daos in
                Arbitrum ecosystem', 'total_amount': 750000000, 'total_percentage': 7.5, 'unlocked_amount': 687758385.3798707,
                'unlocked_percentage': 6.8776, 'unlock_progress': 91.7011}, {'allocation_name': 'Individual Wallets',
                'total_amount': 1205551615, 'total_percentage': 12.0555, 'unlocked_amount': 1205551615, 'unlocked_percentage':
                12.0555, 'unlock_progress': 100}, {'allocation_name': 'Arbitrum DAO Treasury', 'total_amount': 3596494464,
                'total_percentage': 35.9649, 'unlocked_amount': 3596494464, 'unlocked_percentage': 35.9649, 'unlock_progress':
                100}]}]}.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: TokenUnlockAllocationsResultsObject
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.token_unlock_allocations_results_object import TokenUnlockAllocationsResultsObject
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
        from ..models.token_unlock_allocations_results_object import TokenUnlockAllocationsResultsObject
        d = dict(src_dict)
        data = TokenUnlockAllocationsResultsObject.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        token_unlock_allocations_response_model = cls(
            data=data,
            status=status,
        )


        token_unlock_allocations_response_model.additional_properties = d
        return token_unlock_allocations_response_model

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

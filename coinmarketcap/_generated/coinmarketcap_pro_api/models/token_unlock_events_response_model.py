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
  from ..models.token_unlock_events_results_object import TokenUnlockEventsResultsObject





T = TypeVar("T", bound="TokenUnlockEventsResponseModel")



@_attrs_define
class TokenUnlockEventsResponseModel:
    """ 
        Attributes:
            data (TokenUnlockEventsResultsObject): Results of your query returned as an object. Example: {'crypto_id':
                30171, 'name': 'Ethena', 'symbol': 'ENA', 'slug': 'ethena', 'events': [{'date': '2027-01-05T00:00:00.000Z',
                'amount': 171875000, 'amount_percentage': 1.1458, 'is_small_unlock': False, 'allocations': [{'allocation_name':
                'Private Sale investor', 'vesting_type': 'linear', 'amount': 78125000}, {'allocation_name':
                'Team/Advisors/Contractors', 'vesting_type': 'linear', 'amount': 93750000}], 'quotes': [{'crypto_id': 2781,
                'symbol': 'USD', 'value': 21064109.86968861, 'last_updated': '2026-12-29T08:31:17.133Z'}]}, {'date':
                '2027-02-05T00:00:00.000Z', 'amount': 171875000, 'amount_percentage': 1.1458, 'is_small_unlock': False,
                'allocations': [{'allocation_name': 'Private Sale investor', 'vesting_type': 'linear', 'amount': 78125000},
                {'allocation_name': 'Team/Advisors/Contractors', 'vesting_type': 'linear', 'amount': 93750000}], 'quotes':
                [{'crypto_id': 2781, 'symbol': 'USD', 'value': 21064109.86968861, 'last_updated':
                '2026-12-29T08:31:17.133Z'}]}], 'total_size': 15, 'has_more': True}.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: TokenUnlockEventsResultsObject
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.token_unlock_events_results_object import TokenUnlockEventsResultsObject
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
        from ..models.token_unlock_events_results_object import TokenUnlockEventsResultsObject
        d = dict(src_dict)
        data = TokenUnlockEventsResultsObject.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        token_unlock_events_response_model = cls(
            data=data,
            status=status,
        )


        token_unlock_events_response_model.additional_properties = d
        return token_unlock_events_response_model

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

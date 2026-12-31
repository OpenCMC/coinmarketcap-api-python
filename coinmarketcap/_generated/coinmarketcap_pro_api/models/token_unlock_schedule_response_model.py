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
  from ..models.token_unlock_schedule_results_object import TokenUnlockScheduleResultsObject





T = TypeVar("T", bound="TokenUnlockScheduleResponseModel")



@_attrs_define
class TokenUnlockScheduleResponseModel:
    """ 
        Attributes:
            data (TokenUnlockScheduleResultsObject): Results of your query returned as an object. Example: {'crypto_id':
                38616, 'name': 'Coral Finance', 'symbol': 'CORL', 'slug': 'coral-finance', 'allocation_names': ['Investors',
                'Team', 'Treasury', 'Ecosystem Development', 'Community Rewards', 'Liquidity', 'Marketing and Growth'],
                'points': [{'date': '2026-12-28T00:00:00.000Z', 'unlocked_amount': 361336348.2992424, 'allocations':
                [{'allocation_name': 'Investors', 'unlocked_amount': 21296296.66666666}, {'allocation_name': 'Team',
                'unlocked_amount': 8628472.54166666}, {'allocation_name': 'Treasury', 'unlocked_amount': 40950000},
                {'allocation_name': 'Ecosystem Development', 'unlocked_amount': 44550000}, {'allocation_name': 'Community
                Rewards', 'unlocked_amount': 99244909.09090905}, {'allocation_name': 'Liquidity', 'unlocked_amount': 70000000},
                {'allocation_name': 'Marketing and Growth', 'unlocked_amount': 76666670}]}, {'date': '2027-01-04T00:00:00.000Z',
                'unlocked_amount': 361336348.2992424, 'allocations': [{'allocation_name': 'Investors', 'unlocked_amount':
                21296296.66666666}, {'allocation_name': 'Team', 'unlocked_amount': 8628472.54166666}, {'allocation_name':
                'Treasury', 'unlocked_amount': 40950000}, {'allocation_name': 'Ecosystem Development', 'unlocked_amount':
                44550000}, {'allocation_name': 'Community Rewards', 'unlocked_amount': 99244909.09090905}, {'allocation_name':
                'Liquidity', 'unlocked_amount': 70000000}, {'allocation_name': 'Marketing and Growth', 'unlocked_amount':
                76666670}]}, {'date': '2027-01-11T00:00:00.000Z', 'unlocked_amount': 361336348.2992424, 'allocations':
                [{'allocation_name': 'Investors', 'unlocked_amount': 21296296.66666666}, {'allocation_name': 'Team',
                'unlocked_amount': 8628472.54166666}, {'allocation_name': 'Treasury', 'unlocked_amount': 40950000},
                {'allocation_name': 'Ecosystem Development', 'unlocked_amount': 44550000}, {'allocation_name': 'Community
                Rewards', 'unlocked_amount': 99244909.09090905}, {'allocation_name': 'Liquidity', 'unlocked_amount': 70000000},
                {'allocation_name': 'Marketing and Growth', 'unlocked_amount': 76666670}]}]}.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: TokenUnlockScheduleResultsObject
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.token_unlock_schedule_results_object import TokenUnlockScheduleResultsObject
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
        from ..models.token_unlock_schedule_results_object import TokenUnlockScheduleResultsObject
        d = dict(src_dict)
        data = TokenUnlockScheduleResultsObject.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        token_unlock_schedule_response_model = cls(
            data=data,
            status=status,
        )


        token_unlock_schedule_response_model.additional_properties = d
        return token_unlock_schedule_response_model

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

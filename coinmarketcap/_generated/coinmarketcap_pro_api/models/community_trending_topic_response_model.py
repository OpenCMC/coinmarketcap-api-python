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
  from ..models.community_trending_topic_results import CommunityTrendingTopicResults





T = TypeVar("T", bound="CommunityTrendingTopicResponseModel")



@_attrs_define
class CommunityTrendingTopicResponseModel:
    """ 
        Example:
            {'data': [{'topic': 'BTC Price Analysis#', 'rank': 1}, {'topic': 'Macro Insights#', 'rank': 2}, {'topic':
                'Altcoin Season#', 'rank': 3}], 'status': {'timestamp': '2026-10-19T05:15:20.182Z', 'error_code': 0,
                'error_message': None, 'elapsed': 1, 'credit_count': 0}}

        Attributes:
            data (list[CommunityTrendingTopicResults]):
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: list[CommunityTrendingTopicResults]
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.community_trending_topic_results import CommunityTrendingTopicResults
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)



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
        from ..models.community_trending_topic_results import CommunityTrendingTopicResults
        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in (_data):
            data_item = CommunityTrendingTopicResults.from_dict(data_item_data)



            data.append(data_item)


        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        community_trending_topic_response_model = cls(
            data=data,
            status=status,
        )


        community_trending_topic_response_model.additional_properties = d
        return community_trending_topic_response_model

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

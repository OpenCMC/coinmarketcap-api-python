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
  from ..models.content_top_posts_results import ContentTopPostsResults





T = TypeVar("T", bound="ContentLatestPostsResponseModel")



@_attrs_define
class ContentLatestPostsResponseModel:
    """ 
        Example:
            {'data': {'list': [{'post_id': '123456789', 'comments_url':
                '{{baseUrl}}/v1/content/posts/comments?post_id=123456789', 'owner': {'nickname': 'CoinMarketCap', 'avatar_url':
                'https://s3.coinmarketcap.com/static/img/portraits/621c22097aafe46422aa1161.png'}, 'text_content': '$ETH
                regardless of merging or not merging...', 'photos':
                ['https://s3.coinmarketcap.com/static/img/portraits/621c22097aafe46422aa1161.png'], 'comment_count': '5',
                'like_count': '5', 'post_time': '1662643031298', 'currencies': [{'id': 1027, 'symbol': 'ETH', 'slug':
                'ethereum'}], 'language_code': 'en'}, {'post_id': '123456790', 'comments_url':
                '{{baseUrl}}/v1/content/posts/comments?post_id=123456790', 'owner': {'nickname': 'John', 'avatar_url':
                'https://s3.coinmarketcap.com/static/img/portraits/61b9aaca1d79d0637758fdeb.png'}, 'text_content': '$ETH The
                success and the failure are almost...', 'photos':
                ['https://s3.coinmarketcap.com/static/img/portraits/621c22097aafe46422aa1161.png'], 'comment_count': '6',
                'like_count': '60', 'post_time': '1662612816768', 'currencies': [{'id': 1027, 'symbol': 'ETH', 'slug':
                'ethereum'}], 'language_code': 'en'}], 'last_score': '1662903634322'}, 'status': {'timestamp':
                '2026-12-14T15:10:34.639Z', 'error_code': 0, 'error_message': None, 'elapsed': 2, 'credit_count': 0, 'notice':
                None}}

        Attributes:
            data (ContentTopPostsResults): Cntent objects.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: ContentTopPostsResults
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.content_top_posts_results import ContentTopPostsResults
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
        from ..models.content_top_posts_results import ContentTopPostsResults
        d = dict(src_dict)
        data = ContentTopPostsResults.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        content_latest_posts_response_model = cls(
            data=data,
            status=status,
        )


        content_latest_posts_response_model.additional_properties = d
        return content_latest_posts_response_model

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

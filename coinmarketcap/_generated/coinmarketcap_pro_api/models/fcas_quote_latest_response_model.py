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
  from ..models.fcas_quote_latest_cryptocurrency_results_map import FCASQuoteLatestCryptocurrencyResultsMap





T = TypeVar("T", bound="FCASQuoteLatestResponseModel")



@_attrs_define
class FCASQuoteLatestResponseModel:
    """ 
        Attributes:
            data (FCASQuoteLatestCryptocurrencyResultsMap): A map of cryptocurrency objects by ID or symbol (as used in
                query parameters). Example: {'1': {'id': 1, 'name': 'Bitcoin', 'symbol': 'BTC', 'slug': 'bitcoin', 'score': 894,
                'grade': 'A', 'percent_change_24h': 0.56, 'point_change_24h': 5, 'last_updated': '2019-08-08T00:00:00Z'}}.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: FCASQuoteLatestCryptocurrencyResultsMap
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.fcas_quote_latest_cryptocurrency_results_map import FCASQuoteLatestCryptocurrencyResultsMap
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
        from ..models.fcas_quote_latest_cryptocurrency_results_map import FCASQuoteLatestCryptocurrencyResultsMap
        d = dict(src_dict)
        data = FCASQuoteLatestCryptocurrencyResultsMap.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        fcas_quote_latest_response_model = cls(
            data=data,
            status=status,
        )


        fcas_quote_latest_response_model.additional_properties = d
        return fcas_quote_latest_response_model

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

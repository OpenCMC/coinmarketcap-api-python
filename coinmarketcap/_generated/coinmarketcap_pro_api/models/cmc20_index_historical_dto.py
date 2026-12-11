from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.cmc20_index_detail_dto import CMC20IndexDetailDTO





T = TypeVar("T", bound="CMC20IndexHistoricalDTO")



@_attrs_define
class CMC20IndexHistoricalDTO:
    """ 
        Attributes:
            constituents (list[CMC20IndexDetailDTO] | Unset): Array detailing the list of constituents and their weightage.
            update_time (str | Unset): Timestamp (ISO 8601) of the time this record was updated.
            value (float | Unset): Value of CoinMarketCap 20 Index.
     """

    constituents: list[CMC20IndexDetailDTO] | Unset = UNSET
    update_time: str | Unset = UNSET
    value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cmc20_index_detail_dto import CMC20IndexDetailDTO
        constituents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.constituents, Unset):
            constituents = []
            for constituents_item_data in self.constituents:
                constituents_item = constituents_item_data.to_dict()
                constituents.append(constituents_item)



        update_time = self.update_time

        value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if constituents is not UNSET:
            field_dict["constituents"] = constituents
        if update_time is not UNSET:
            field_dict["update_time"] = update_time
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cmc20_index_detail_dto import CMC20IndexDetailDTO
        d = dict(src_dict)
        _constituents = d.pop("constituents", UNSET)
        constituents: list[CMC20IndexDetailDTO] | Unset = UNSET
        if _constituents is not UNSET:
            constituents = []
            for constituents_item_data in _constituents:
                constituents_item = CMC20IndexDetailDTO.from_dict(constituents_item_data)



                constituents.append(constituents_item)


        update_time = d.pop("update_time", UNSET)

        value = d.pop("value", UNSET)

        cmc20_index_historical_dto = cls(
            constituents=constituents,
            update_time=update_time,
            value=value,
        )


        cmc20_index_historical_dto.additional_properties = d
        return cmc20_index_historical_dto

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

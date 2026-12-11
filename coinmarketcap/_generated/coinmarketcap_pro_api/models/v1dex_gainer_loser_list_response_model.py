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
  from ..models.gainer_leader_board_response_dto import GainerLeaderBoardResponseDTO





T = TypeVar("T", bound="V1DEXGainerLoserListResponseModel")



@_attrs_define
class V1DEXGainerLoserListResponseModel:
    """ 
        Attributes:
            data (GainerLeaderBoardResponseDTO): Response object for the Gainer Leaderboard API
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: GainerLeaderBoardResponseDTO
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.gainer_leader_board_response_dto import GainerLeaderBoardResponseDTO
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
        from ..models.gainer_leader_board_response_dto import GainerLeaderBoardResponseDTO
        d = dict(src_dict)
        data = GainerLeaderBoardResponseDTO.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        v1dex_gainer_loser_list_response_model = cls(
            data=data,
            status=status,
        )


        v1dex_gainer_loser_list_response_model.additional_properties = d
        return v1dex_gainer_loser_list_response_model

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

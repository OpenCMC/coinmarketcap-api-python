from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.status_4 import Status4





T = TypeVar("T", bound="HTTPStatus500ErrorObject")



@_attrs_define
class HTTPStatus500ErrorObject:
    """ Internal Server Error

        Attributes:
            status (Status4 | Unset):
     """

    status: Status4 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.status_4 import Status4
        status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.status_4 import Status4
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: Status4 | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = Status4.from_dict(_status)




        http_status_500_error_object = cls(
            status=status,
        )


        http_status_500_error_object.additional_properties = d
        return http_status_500_error_object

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

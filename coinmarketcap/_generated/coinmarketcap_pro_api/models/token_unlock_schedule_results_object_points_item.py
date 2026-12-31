from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.token_unlock_schedule_results_object_points_item_allocations_item import TokenUnlockScheduleResultsObjectPointsItemAllocationsItem





T = TypeVar("T", bound="TokenUnlockScheduleResultsObjectPointsItem")



@_attrs_define
class TokenUnlockScheduleResultsObjectPointsItem:
    """ 
        Attributes:
            date (datetime.datetime | Unset): Time of the point, at 00:00 UTC.
            unlocked_amount (float | Unset): Total tokens unlocked up to this time, across all allocations.
            allocations (list[TokenUnlockScheduleResultsObjectPointsItemAllocationsItem] | Unset): One entry per allocation,
                in the order of `allocation_names`.
     """

    date: datetime.datetime | Unset = UNSET
    unlocked_amount: float | Unset = UNSET
    allocations: list[TokenUnlockScheduleResultsObjectPointsItemAllocationsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.token_unlock_schedule_results_object_points_item_allocations_item import TokenUnlockScheduleResultsObjectPointsItemAllocationsItem
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        unlocked_amount = self.unlocked_amount

        allocations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allocations, Unset):
            allocations = []
            for allocations_item_data in self.allocations:
                allocations_item = allocations_item_data.to_dict()
                allocations.append(allocations_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if unlocked_amount is not UNSET:
            field_dict["unlocked_amount"] = unlocked_amount
        if allocations is not UNSET:
            field_dict["allocations"] = allocations

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_unlock_schedule_results_object_points_item_allocations_item import TokenUnlockScheduleResultsObjectPointsItemAllocationsItem
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.datetime | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = isoparse(_date)




        unlocked_amount = d.pop("unlocked_amount", UNSET)

        _allocations = d.pop("allocations", UNSET)
        allocations: list[TokenUnlockScheduleResultsObjectPointsItemAllocationsItem] | Unset = UNSET
        if _allocations is not UNSET:
            allocations = []
            for allocations_item_data in _allocations:
                allocations_item = TokenUnlockScheduleResultsObjectPointsItemAllocationsItem.from_dict(allocations_item_data)



                allocations.append(allocations_item)


        token_unlock_schedule_results_object_points_item = cls(
            date=date,
            unlocked_amount=unlocked_amount,
            allocations=allocations,
        )


        token_unlock_schedule_results_object_points_item.additional_properties = d
        return token_unlock_schedule_results_object_points_item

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

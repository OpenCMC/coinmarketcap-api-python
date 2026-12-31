from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TokenUnlockScheduleResultsObjectPointsItemAllocationsItem")



@_attrs_define
class TokenUnlockScheduleResultsObjectPointsItemAllocationsItem:
    """ 
        Attributes:
            allocation_name (str | Unset): The project's own label for the allocation.
            unlocked_amount (float | Unset): Tokens of this allocation unlocked up to this time. `0` before its first
                unlock.
     """

    allocation_name: str | Unset = UNSET
    unlocked_amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        allocation_name = self.allocation_name

        unlocked_amount = self.unlocked_amount


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if allocation_name is not UNSET:
            field_dict["allocation_name"] = allocation_name
        if unlocked_amount is not UNSET:
            field_dict["unlocked_amount"] = unlocked_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allocation_name = d.pop("allocation_name", UNSET)

        unlocked_amount = d.pop("unlocked_amount", UNSET)

        token_unlock_schedule_results_object_points_item_allocations_item = cls(
            allocation_name=allocation_name,
            unlocked_amount=unlocked_amount,
        )


        token_unlock_schedule_results_object_points_item_allocations_item.additional_properties = d
        return token_unlock_schedule_results_object_points_item_allocations_item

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

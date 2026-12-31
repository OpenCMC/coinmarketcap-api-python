from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TokenUnlockEventsResultsObjectEventsItemAllocationsItem")



@_attrs_define
class TokenUnlockEventsResultsObjectEventsItemAllocationsItem:
    """ 
        Attributes:
            allocation_name (str | Unset): The project's own label for the allocation, for example `Investors` or `Team`.
                Names are not normalised across projects.
            vesting_type (str | Unset): How the allocation is released, for example `linear` or `cliff`.
            amount (float | Unset): Tokens released to this allocation.
     """

    allocation_name: str | Unset = UNSET
    vesting_type: str | Unset = UNSET
    amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        allocation_name = self.allocation_name

        vesting_type = self.vesting_type

        amount = self.amount


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if allocation_name is not UNSET:
            field_dict["allocation_name"] = allocation_name
        if vesting_type is not UNSET:
            field_dict["vesting_type"] = vesting_type
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allocation_name = d.pop("allocation_name", UNSET)

        vesting_type = d.pop("vesting_type", UNSET)

        amount = d.pop("amount", UNSET)

        token_unlock_events_results_object_events_item_allocations_item = cls(
            allocation_name=allocation_name,
            vesting_type=vesting_type,
            amount=amount,
        )


        token_unlock_events_results_object_events_item_allocations_item.additional_properties = d
        return token_unlock_events_results_object_events_item_allocations_item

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

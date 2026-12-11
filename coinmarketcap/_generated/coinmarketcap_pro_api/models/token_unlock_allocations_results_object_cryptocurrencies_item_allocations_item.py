from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem")



@_attrs_define
class TokenUnlockAllocationsResultsObjectCryptocurrenciesItemAllocationsItem:
    """ 
        Attributes:
            allocation_name (str | Unset): The project's own label for the allocation, for example `Investors` or `Team`.
                Names are not normalised across projects.
            total_amount (float | Unset): Tokens assigned to this allocation over the whole schedule.
            total_percentage (float | Unset): `total_amount` as percentage points of max supply.
            unlocked_amount (float | Unset): Tokens of this allocation unlocked to date.
            unlocked_percentage (float | Unset): `unlocked_amount` as percentage points of max supply.
            unlock_progress (float | Unset): Share of this allocation's own total that has unlocked: `unlocked_amount` /
                `total_amount` × 100. `100` means fully vested.
     """

    allocation_name: str | Unset = UNSET
    total_amount: float | Unset = UNSET
    total_percentage: float | Unset = UNSET
    unlocked_amount: float | Unset = UNSET
    unlocked_percentage: float | Unset = UNSET
    unlock_progress: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        allocation_name = self.allocation_name

        total_amount = self.total_amount

        total_percentage = self.total_percentage

        unlocked_amount = self.unlocked_amount

        unlocked_percentage = self.unlocked_percentage

        unlock_progress = self.unlock_progress


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if allocation_name is not UNSET:
            field_dict["allocation_name"] = allocation_name
        if total_amount is not UNSET:
            field_dict["total_amount"] = total_amount
        if total_percentage is not UNSET:
            field_dict["total_percentage"] = total_percentage
        if unlocked_amount is not UNSET:
            field_dict["unlocked_amount"] = unlocked_amount
        if unlocked_percentage is not UNSET:
            field_dict["unlocked_percentage"] = unlocked_percentage
        if unlock_progress is not UNSET:
            field_dict["unlock_progress"] = unlock_progress

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allocation_name = d.pop("allocation_name", UNSET)

        total_amount = d.pop("total_amount", UNSET)

        total_percentage = d.pop("total_percentage", UNSET)

        unlocked_amount = d.pop("unlocked_amount", UNSET)

        unlocked_percentage = d.pop("unlocked_percentage", UNSET)

        unlock_progress = d.pop("unlock_progress", UNSET)

        token_unlock_allocations_results_object_cryptocurrencies_item_allocations_item = cls(
            allocation_name=allocation_name,
            total_amount=total_amount,
            total_percentage=total_percentage,
            unlocked_amount=unlocked_amount,
            unlocked_percentage=unlocked_percentage,
            unlock_progress=unlock_progress,
        )


        token_unlock_allocations_results_object_cryptocurrencies_item_allocations_item.additional_properties = d
        return token_unlock_allocations_results_object_cryptocurrencies_item_allocations_item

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

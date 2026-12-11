from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item_vesting_type import check_token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item_vesting_type
from ..models.token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item_vesting_type import TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItemVestingType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem")



@_attrs_define
class TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItem:
    """ 
        Attributes:
            allocation_name (str | Unset): The project's own label for the allocation, for example `Investors` or `Team`.
                Names are not normalised across projects.
            vesting_type (TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItemVestingType | Unset): How this
                allocation vests.
            amount (float | Unset): Tokens released from this allocation.
     """

    allocation_name: str | Unset = UNSET
    vesting_type: TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItemVestingType | Unset = UNSET
    amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        allocation_name = self.allocation_name

        vesting_type: str | Unset = UNSET
        if not isinstance(self.vesting_type, Unset):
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

        _vesting_type = d.pop("vesting_type", UNSET)
        vesting_type: TokenUnlocksCryptocurrencyObjectNextUnlockType0AllocationsItemVestingType | Unset
        if isinstance(_vesting_type,  Unset):
            vesting_type = UNSET
        else:
            vesting_type = check_token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item_vesting_type(_vesting_type)




        amount = d.pop("amount", UNSET)

        token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item = cls(
            allocation_name=allocation_name,
            vesting_type=vesting_type,
            amount=amount,
        )


        token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item.additional_properties = d
        return token_unlocks_cryptocurrency_object_next_unlock_type_0_allocations_item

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0")



@_attrs_define
class BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0:
    """ The same chain in the DEX endpoints. `null` for Bitcoin and Litecoin, which are not DEX platforms.

        Attributes:
            platform_id (int | Unset): DEX platform ID. Example: 1.
            platform_name (str | Unset): DEX platform name. Example: Ethereum.
            platform_slug (str | Unset): DEX platform slug. Example: ethereum.
     """

    platform_id: int | Unset = UNSET
    platform_name: str | Unset = UNSET
    platform_slug: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        platform_id = self.platform_id

        platform_name = self.platform_name

        platform_slug = self.platform_slug


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if platform_id is not UNSET:
            field_dict["platform_id"] = platform_id
        if platform_name is not UNSET:
            field_dict["platform_name"] = platform_name
        if platform_slug is not UNSET:
            field_dict["platform_slug"] = platform_slug

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        platform_id = d.pop("platform_id", UNSET)

        platform_name = d.pop("platform_name", UNSET)

        platform_slug = d.pop("platform_slug", UNSET)

        blockchain_statistics_latest_v5_results_object_blockchains_item_platform_type_0 = cls(
            platform_id=platform_id,
            platform_name=platform_name,
            platform_slug=platform_slug,
        )


        blockchain_statistics_latest_v5_results_object_blockchains_item_platform_type_0.additional_properties = d
        return blockchain_statistics_latest_v5_results_object_blockchains_item_platform_type_0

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

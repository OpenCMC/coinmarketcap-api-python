from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="Model3")



@_attrs_define
class Model3:
    """ 
        Attributes:
            id (float | Unset):
            symbol (str | Unset):
            slug (str | Unset):
            asset_type (str | Unset): Type of this asset, for example `crypto`.
     """

    id: float | Unset = UNSET
    symbol: str | Unset = UNSET
    slug: str | Unset = UNSET
    asset_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        symbol = self.symbol

        slug = self.slug

        asset_type = self.asset_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if slug is not UNSET:
            field_dict["slug"] = slug
        if asset_type is not UNSET:
            field_dict["assetType"] = asset_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        symbol = d.pop("symbol", UNSET)

        slug = d.pop("slug", UNSET)

        asset_type = d.pop("assetType", UNSET)

        model_3 = cls(
            id=id,
            symbol=symbol,
            slug=slug,
            asset_type=asset_type,
        )


        model_3.additional_properties = d
        return model_3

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

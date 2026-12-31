from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LiquidationMapLevelObject")



@_attrs_define
class LiquidationMapLevelObject:
    """ The liquidation level of one price band.

        Attributes:
            amount (float | Unset): Value of the positions that would be liquidated in this band, in `currency`.
            leverage (int | None | Unset): Leverage at which a position opened now would be liquidated in this band, rounded
                down. `null` when the band is on the other side of `mark_price`.
            price_low (float | Unset): Lower edge of the band, included.
            price_high (float | Unset): Upper edge of the band, not included.
            amount_base (float | Unset): Size of those positions in the coin.
            cumulative_amount (float | Unset): Sum of `amount` from the first band of the list through this one.
            cumulative_amount_base (float | Unset): Sum of `amount_base` from the first band of the list through this one.
            leverage_band (None | str | Unset): The range `leverage` falls in: `1x-4x`, `5x-9x`, `10x-24x`, `25x-49x`,
                `50x-99x`, `100x-124x` or `125x+`. `null` when `leverage` is `null`.
     """

    amount: float | Unset = UNSET
    leverage: int | None | Unset = UNSET
    price_low: float | Unset = UNSET
    price_high: float | Unset = UNSET
    amount_base: float | Unset = UNSET
    cumulative_amount: float | Unset = UNSET
    cumulative_amount_base: float | Unset = UNSET
    leverage_band: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        leverage: int | None | Unset
        if isinstance(self.leverage, Unset):
            leverage = UNSET
        else:
            leverage = self.leverage

        price_low = self.price_low

        price_high = self.price_high

        amount_base = self.amount_base

        cumulative_amount = self.cumulative_amount

        cumulative_amount_base = self.cumulative_amount_base

        leverage_band: None | str | Unset
        if isinstance(self.leverage_band, Unset):
            leverage_band = UNSET
        else:
            leverage_band = self.leverage_band


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if amount is not UNSET:
            field_dict["amount"] = amount
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if price_low is not UNSET:
            field_dict["price_low"] = price_low
        if price_high is not UNSET:
            field_dict["price_high"] = price_high
        if amount_base is not UNSET:
            field_dict["amount_base"] = amount_base
        if cumulative_amount is not UNSET:
            field_dict["cumulative_amount"] = cumulative_amount
        if cumulative_amount_base is not UNSET:
            field_dict["cumulative_amount_base"] = cumulative_amount_base
        if leverage_band is not UNSET:
            field_dict["leverage_band"] = leverage_band

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        def _parse_leverage(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        leverage = _parse_leverage(d.pop("leverage", UNSET))


        price_low = d.pop("price_low", UNSET)

        price_high = d.pop("price_high", UNSET)

        amount_base = d.pop("amount_base", UNSET)

        cumulative_amount = d.pop("cumulative_amount", UNSET)

        cumulative_amount_base = d.pop("cumulative_amount_base", UNSET)

        def _parse_leverage_band(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leverage_band = _parse_leverage_band(d.pop("leverage_band", UNSET))


        liquidation_map_level_object = cls(
            amount=amount,
            leverage=leverage,
            price_low=price_low,
            price_high=price_high,
            amount_base=amount_base,
            cumulative_amount=cumulative_amount,
            cumulative_amount_base=cumulative_amount_base,
            leverage_band=leverage_band,
        )


        liquidation_map_level_object.additional_properties = d
        return liquidation_map_level_object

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

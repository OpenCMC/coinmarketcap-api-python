from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="FearAndGreedHistoricalFearAndGreedObject")



@_attrs_define
class FearAndGreedHistoricalFearAndGreedObject:
    """ Fear and Greed Historical

        Attributes:
            timestamp (str): Timestamp of when this historical quote was recorded.
            value (int): The value of CMC Fear and Greed.

                When the value is closer to 0, the market is in Extreme Fear, and investors have over-sold irrationally.

                When the value is closer to 100, the market is in Extreme Greed, indicating a likely market correction.
            value_classification (str): The value classication of CMC Fear and Greed.

                1 ≤ x < 20: Extreme Fear
                20 ≤ x < 40: Fear
                40 ≤ x < 60: Neutral
                60 ≤ x < 80: Greed
                80 ≤ x ≤ 100: Extreme Greed
     """

    timestamp: str
    value: int
    value_classification: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        timestamp = self.timestamp

        value = self.value

        value_classification = self.value_classification


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "timestamp": timestamp,
            "value": value,
            "value_classification": value_classification,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        timestamp = d.pop("timestamp")

        value = d.pop("value")

        value_classification = d.pop("value_classification")

        fear_and_greed_historical_fear_and_greed_object = cls(
            timestamp=timestamp,
            value=value,
            value_classification=value_classification,
        )


        fear_and_greed_historical_fear_and_greed_object.additional_properties = d
        return fear_and_greed_historical_fear_and_greed_object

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.token_unlock_schedule_results_object_points_item import TokenUnlockScheduleResultsObjectPointsItem





T = TypeVar("T", bound="TokenUnlockScheduleResultsObject")



@_attrs_define
class TokenUnlockScheduleResultsObject:
    """ Results of your query returned as an object.

        Example:
            {'crypto_id': 38616, 'name': 'Coral Finance', 'symbol': 'CORL', 'slug': 'coral-finance', 'allocation_names':
                ['Investors', 'Team', 'Treasury', 'Ecosystem Development', 'Community Rewards', 'Liquidity', 'Marketing and
                Growth'], 'points': [{'date': '2026-12-28T00:00:00.000Z', 'unlocked_amount': 361336348.2992424, 'allocations':
                [{'allocation_name': 'Investors', 'unlocked_amount': 21296296.66666666}, {'allocation_name': 'Team',
                'unlocked_amount': 8628472.54166666}, {'allocation_name': 'Treasury', 'unlocked_amount': 40950000},
                {'allocation_name': 'Ecosystem Development', 'unlocked_amount': 44550000}, {'allocation_name': 'Community
                Rewards', 'unlocked_amount': 99244909.09090905}, {'allocation_name': 'Liquidity', 'unlocked_amount': 70000000},
                {'allocation_name': 'Marketing and Growth', 'unlocked_amount': 76666670}]}, {'date': '2027-01-04T00:00:00.000Z',
                'unlocked_amount': 361336348.2992424, 'allocations': [{'allocation_name': 'Investors', 'unlocked_amount':
                21296296.66666666}, {'allocation_name': 'Team', 'unlocked_amount': 8628472.54166666}, {'allocation_name':
                'Treasury', 'unlocked_amount': 40950000}, {'allocation_name': 'Ecosystem Development', 'unlocked_amount':
                44550000}, {'allocation_name': 'Community Rewards', 'unlocked_amount': 99244909.09090905}, {'allocation_name':
                'Liquidity', 'unlocked_amount': 70000000}, {'allocation_name': 'Marketing and Growth', 'unlocked_amount':
                76666670}]}, {'date': '2027-01-11T00:00:00.000Z', 'unlocked_amount': 361336348.2992424, 'allocations':
                [{'allocation_name': 'Investors', 'unlocked_amount': 21296296.66666666}, {'allocation_name': 'Team',
                'unlocked_amount': 8628472.54166666}, {'allocation_name': 'Treasury', 'unlocked_amount': 40950000},
                {'allocation_name': 'Ecosystem Development', 'unlocked_amount': 44550000}, {'allocation_name': 'Community
                Rewards', 'unlocked_amount': 99244909.09090905}, {'allocation_name': 'Liquidity', 'unlocked_amount': 70000000},
                {'allocation_name': 'Marketing and Growth', 'unlocked_amount': 76666670}]}]}

        Attributes:
            crypto_id (int | Unset): CoinMarketCap cryptocurrency ID. Example: 38616.
            name (str | Unset): Cryptocurrency name. Example: Coral Finance.
            symbol (str | Unset): Cryptocurrency symbol. Example: CORL.
            slug (str | Unset): Cryptocurrency slug. Example: coral-finance.
            allocation_names (list[str] | Unset): The coin's allocations, in the order used in every point.
            points (list[TokenUnlockScheduleResultsObjectPointsItem] | Unset): One object per interval, oldest first. Empty
                when the range is outside the schedule.
     """

    crypto_id: int | Unset = UNSET
    name: str | Unset = UNSET
    symbol: str | Unset = UNSET
    slug: str | Unset = UNSET
    allocation_names: list[str] | Unset = UNSET
    points: list[TokenUnlockScheduleResultsObjectPointsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.token_unlock_schedule_results_object_points_item import TokenUnlockScheduleResultsObjectPointsItem
        crypto_id = self.crypto_id

        name = self.name

        symbol = self.symbol

        slug = self.slug

        allocation_names: list[str] | Unset = UNSET
        if not isinstance(self.allocation_names, Unset):
            allocation_names = self.allocation_names



        points: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.points, Unset):
            points = []
            for points_item_data in self.points:
                points_item = points_item_data.to_dict()
                points.append(points_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id
        if name is not UNSET:
            field_dict["name"] = name
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if slug is not UNSET:
            field_dict["slug"] = slug
        if allocation_names is not UNSET:
            field_dict["allocation_names"] = allocation_names
        if points is not UNSET:
            field_dict["points"] = points

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_unlock_schedule_results_object_points_item import TokenUnlockScheduleResultsObjectPointsItem
        d = dict(src_dict)
        crypto_id = d.pop("crypto_id", UNSET)

        name = d.pop("name", UNSET)

        symbol = d.pop("symbol", UNSET)

        slug = d.pop("slug", UNSET)

        allocation_names = cast(list[str], d.pop("allocation_names", UNSET))


        _points = d.pop("points", UNSET)
        points: list[TokenUnlockScheduleResultsObjectPointsItem] | Unset = UNSET
        if _points is not UNSET:
            points = []
            for points_item_data in _points:
                points_item = TokenUnlockScheduleResultsObjectPointsItem.from_dict(points_item_data)



                points.append(points_item)


        token_unlock_schedule_results_object = cls(
            crypto_id=crypto_id,
            name=name,
            symbol=symbol,
            slug=slug,
            allocation_names=allocation_names,
            points=points,
        )


        token_unlock_schedule_results_object.additional_properties = d
        return token_unlock_schedule_results_object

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

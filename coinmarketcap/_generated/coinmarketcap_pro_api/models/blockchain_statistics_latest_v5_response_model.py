from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.api_status_object import APIStatusObject
  from ..models.blockchain_statistics_latest_v5_results_object import BlockchainStatisticsLatestV5ResultsObject





T = TypeVar("T", bound="BlockchainStatisticsLatestV5ResponseModel")



@_attrs_define
class BlockchainStatisticsLatestV5ResponseModel:
    """ 
        Attributes:
            data (BlockchainStatisticsLatestV5ResultsObject): Results of your query returned as an object. Example:
                {'blockchains': [{'name': 'Litecoin', 'symbol': 'LTC', 'slug': 'litecoin', 'platform': None, 'difficulty':
                76223668.07088809, 'crypto_id': 2, 'consensus_mechanism': 'proof_of_work', 'latest_block_height': 3238285,
                'latest_block_hash': 'b3bbcd6c4b69656545140fe436680e3f8b1adf299f8e16265f86f74941dae888',
                'latest_block_timestamp': '2026-12-29T08:20:47.000Z', 'first_block_timestamp': '2011-10-07T07:31:05.000Z',
                'num_transactions': 430978860, 'num_pending_transactions': 232, 'tps_24h': 5.2886, 'hashrate_24h':
                '2168067292987826', 'block_reward_static': 6.25, 'reduction_rate': 50, 'halving_interval_blocks': 840000,
                'next_halving_block_height': 3360000, 'last_updated': '2026-12-29T08:24:09.000Z'}, {'name': 'Ethereum',
                'symbol': 'ETH', 'slug': 'ethereum', 'platform': {'platform_id': 1, 'platform_name': 'Ethereum',
                'platform_slug': 'ethereum'}, 'difficulty': None, 'crypto_id': 1027, 'consensus_mechanism': 'proof_of_stake',
                'latest_block_height': 26734782, 'latest_block_hash':
                '0xecdf9208e7372cf7b6ff6239a9852feabf88ed13cf19083a2912f800b99cf9e2', 'latest_block_timestamp':
                '2026-12-29T08:29:11.000Z', 'first_block_timestamp': '2015-07-30T15:26:28.000Z', 'num_transactions': 3934456234,
                'num_pending_transactions': 174, 'tps_24h': 21.6461, 'hashrate_24h': None, 'block_reward_static': None,
                'reduction_rate': None, 'halving_interval_blocks': None, 'next_halving_block_height': None, 'last_updated':
                '2026-12-29T08:29:22.000Z'}]}.
            status (APIStatusObject | Unset): Standardized status object for API calls.
     """

    data: BlockchainStatisticsLatestV5ResultsObject
    status: APIStatusObject | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_status_object import APIStatusObject
        from ..models.blockchain_statistics_latest_v5_results_object import BlockchainStatisticsLatestV5ResultsObject
        data = self.data.to_dict()

        status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
        })
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_status_object import APIStatusObject
        from ..models.blockchain_statistics_latest_v5_results_object import BlockchainStatisticsLatestV5ResultsObject
        d = dict(src_dict)
        data = BlockchainStatisticsLatestV5ResultsObject.from_dict(d.pop("data"))




        _status = d.pop("status", UNSET)
        status: APIStatusObject | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = APIStatusObject.from_dict(_status)




        blockchain_statistics_latest_v5_response_model = cls(
            data=data,
            status=status,
        )


        blockchain_statistics_latest_v5_response_model.additional_properties = d
        return blockchain_statistics_latest_v5_response_model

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

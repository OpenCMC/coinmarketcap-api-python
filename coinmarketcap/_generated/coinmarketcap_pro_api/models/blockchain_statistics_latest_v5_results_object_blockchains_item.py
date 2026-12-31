from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.blockchain_statistics_latest_v5_results_object_blockchains_item_consensus_mechanism import BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemConsensusMechanism
from ..models.blockchain_statistics_latest_v5_results_object_blockchains_item_consensus_mechanism import check_blockchain_statistics_latest_v5_results_object_blockchains_item_consensus_mechanism
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.blockchain_statistics_latest_v5_results_object_blockchains_item_platform_type_0 import BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0





T = TypeVar("T", bound="BlockchainStatisticsLatestV5ResultsObjectBlockchainsItem")



@_attrs_define
class BlockchainStatisticsLatestV5ResultsObjectBlockchainsItem:
    """ 
        Attributes:
            name (str | Unset): Name of the chain's native coin. Example: Litecoin.
            symbol (str | Unset): Symbol of the chain's native coin. Example: LTC.
            slug (str | Unset): Slug of the chain's native coin. Example: litecoin.
            platform (BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0 | None | Unset): The same chain
                in the DEX endpoints. `null` for Bitcoin and Litecoin, which are not DEX platforms.
            difficulty (float | None | Unset): Current mining difficulty. `null` for proof-of-stake chains.
            crypto_id (int | Unset): CoinMarketCap ID of the chain's native coin. Example: 2.
            consensus_mechanism (BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemConsensusMechanism | Unset): How
                the chain agrees on new blocks.
            latest_block_height (int | Unset): Height of the newest block. The genesis block is height `0`.
            latest_block_hash (str | Unset): Hash of the newest block.
            latest_block_timestamp (datetime.datetime | Unset): Time in the header of the newest block.
            first_block_timestamp (datetime.datetime | Unset): Time of the genesis block. For Ethereum, the time of block 1.
            num_transactions (int | Unset): Number of transactions since the genesis block.
            num_pending_transactions (int | Unset): Number of transactions waiting to be included in a block.
            tps_24h (float | Unset): Average transactions per second over the last 24 hours.
            hashrate_24h (None | str | Unset): Average hashrate over the last 24 hours, in hashes per second. Returned as a
                string because it can be larger than the biggest integer many languages handle safely. `null` for proof-of-stake
                chains.
            block_reward_static (float | None | Unset): Reward of the newest block in the native coin, without fees. `null`
                for proof-of-stake chains.
            reduction_rate (float | None | Unset): How much each halving cuts the block reward, in percent (`50` means 50%).
                `null` for proof-of-stake chains.
            halving_interval_blocks (int | None | Unset): Number of blocks between halvings. `null` for proof-of-stake
                chains.
            next_halving_block_height (int | None | Unset): Block height of the next halving. `null` for proof-of-stake
                chains.
            last_updated (datetime.datetime | Unset): When CoinMarketCap last refreshed this record.
     """

    name: str | Unset = UNSET
    symbol: str | Unset = UNSET
    slug: str | Unset = UNSET
    platform: BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0 | None | Unset = UNSET
    difficulty: float | None | Unset = UNSET
    crypto_id: int | Unset = UNSET
    consensus_mechanism: BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemConsensusMechanism | Unset = UNSET
    latest_block_height: int | Unset = UNSET
    latest_block_hash: str | Unset = UNSET
    latest_block_timestamp: datetime.datetime | Unset = UNSET
    first_block_timestamp: datetime.datetime | Unset = UNSET
    num_transactions: int | Unset = UNSET
    num_pending_transactions: int | Unset = UNSET
    tps_24h: float | Unset = UNSET
    hashrate_24h: None | str | Unset = UNSET
    block_reward_static: float | None | Unset = UNSET
    reduction_rate: float | None | Unset = UNSET
    halving_interval_blocks: int | None | Unset = UNSET
    next_halving_block_height: int | None | Unset = UNSET
    last_updated: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.blockchain_statistics_latest_v5_results_object_blockchains_item_platform_type_0 import BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0
        name = self.name

        symbol = self.symbol

        slug = self.slug

        platform: dict[str, Any] | None | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        elif isinstance(self.platform, BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0):
            platform = self.platform.to_dict()
        else:
            platform = self.platform

        difficulty: float | None | Unset
        if isinstance(self.difficulty, Unset):
            difficulty = UNSET
        else:
            difficulty = self.difficulty

        crypto_id = self.crypto_id

        consensus_mechanism: str | Unset = UNSET
        if not isinstance(self.consensus_mechanism, Unset):
            consensus_mechanism = self.consensus_mechanism


        latest_block_height = self.latest_block_height

        latest_block_hash = self.latest_block_hash

        latest_block_timestamp: str | Unset = UNSET
        if not isinstance(self.latest_block_timestamp, Unset):
            latest_block_timestamp = self.latest_block_timestamp.isoformat()

        first_block_timestamp: str | Unset = UNSET
        if not isinstance(self.first_block_timestamp, Unset):
            first_block_timestamp = self.first_block_timestamp.isoformat()

        num_transactions = self.num_transactions

        num_pending_transactions = self.num_pending_transactions

        tps_24h = self.tps_24h

        hashrate_24h: None | str | Unset
        if isinstance(self.hashrate_24h, Unset):
            hashrate_24h = UNSET
        else:
            hashrate_24h = self.hashrate_24h

        block_reward_static: float | None | Unset
        if isinstance(self.block_reward_static, Unset):
            block_reward_static = UNSET
        else:
            block_reward_static = self.block_reward_static

        reduction_rate: float | None | Unset
        if isinstance(self.reduction_rate, Unset):
            reduction_rate = UNSET
        else:
            reduction_rate = self.reduction_rate

        halving_interval_blocks: int | None | Unset
        if isinstance(self.halving_interval_blocks, Unset):
            halving_interval_blocks = UNSET
        else:
            halving_interval_blocks = self.halving_interval_blocks

        next_halving_block_height: int | None | Unset
        if isinstance(self.next_halving_block_height, Unset):
            next_halving_block_height = UNSET
        else:
            next_halving_block_height = self.next_halving_block_height

        last_updated: str | Unset = UNSET
        if not isinstance(self.last_updated, Unset):
            last_updated = self.last_updated.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if slug is not UNSET:
            field_dict["slug"] = slug
        if platform is not UNSET:
            field_dict["platform"] = platform
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if crypto_id is not UNSET:
            field_dict["crypto_id"] = crypto_id
        if consensus_mechanism is not UNSET:
            field_dict["consensus_mechanism"] = consensus_mechanism
        if latest_block_height is not UNSET:
            field_dict["latest_block_height"] = latest_block_height
        if latest_block_hash is not UNSET:
            field_dict["latest_block_hash"] = latest_block_hash
        if latest_block_timestamp is not UNSET:
            field_dict["latest_block_timestamp"] = latest_block_timestamp
        if first_block_timestamp is not UNSET:
            field_dict["first_block_timestamp"] = first_block_timestamp
        if num_transactions is not UNSET:
            field_dict["num_transactions"] = num_transactions
        if num_pending_transactions is not UNSET:
            field_dict["num_pending_transactions"] = num_pending_transactions
        if tps_24h is not UNSET:
            field_dict["tps_24h"] = tps_24h
        if hashrate_24h is not UNSET:
            field_dict["hashrate_24h"] = hashrate_24h
        if block_reward_static is not UNSET:
            field_dict["block_reward_static"] = block_reward_static
        if reduction_rate is not UNSET:
            field_dict["reduction_rate"] = reduction_rate
        if halving_interval_blocks is not UNSET:
            field_dict["halving_interval_blocks"] = halving_interval_blocks
        if next_halving_block_height is not UNSET:
            field_dict["next_halving_block_height"] = next_halving_block_height
        if last_updated is not UNSET:
            field_dict["last_updated"] = last_updated

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.blockchain_statistics_latest_v5_results_object_blockchains_item_platform_type_0 import BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        symbol = d.pop("symbol", UNSET)

        slug = d.pop("slug", UNSET)

        def _parse_platform(data: object) -> BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                platform_type_0 = BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0.from_dict(data)



                return platform_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemPlatformType0 | None | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))


        def _parse_difficulty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        difficulty = _parse_difficulty(d.pop("difficulty", UNSET))


        crypto_id = d.pop("crypto_id", UNSET)

        _consensus_mechanism = d.pop("consensus_mechanism", UNSET)
        consensus_mechanism: BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemConsensusMechanism | Unset
        if isinstance(_consensus_mechanism,  Unset):
            consensus_mechanism = UNSET
        else:
            consensus_mechanism = check_blockchain_statistics_latest_v5_results_object_blockchains_item_consensus_mechanism(_consensus_mechanism)




        latest_block_height = d.pop("latest_block_height", UNSET)

        latest_block_hash = d.pop("latest_block_hash", UNSET)

        _latest_block_timestamp = d.pop("latest_block_timestamp", UNSET)
        latest_block_timestamp: datetime.datetime | Unset
        if isinstance(_latest_block_timestamp,  Unset):
            latest_block_timestamp = UNSET
        else:
            latest_block_timestamp = isoparse(_latest_block_timestamp)




        _first_block_timestamp = d.pop("first_block_timestamp", UNSET)
        first_block_timestamp: datetime.datetime | Unset
        if isinstance(_first_block_timestamp,  Unset):
            first_block_timestamp = UNSET
        else:
            first_block_timestamp = isoparse(_first_block_timestamp)




        num_transactions = d.pop("num_transactions", UNSET)

        num_pending_transactions = d.pop("num_pending_transactions", UNSET)

        tps_24h = d.pop("tps_24h", UNSET)

        def _parse_hashrate_24h(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hashrate_24h = _parse_hashrate_24h(d.pop("hashrate_24h", UNSET))


        def _parse_block_reward_static(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        block_reward_static = _parse_block_reward_static(d.pop("block_reward_static", UNSET))


        def _parse_reduction_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        reduction_rate = _parse_reduction_rate(d.pop("reduction_rate", UNSET))


        def _parse_halving_interval_blocks(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        halving_interval_blocks = _parse_halving_interval_blocks(d.pop("halving_interval_blocks", UNSET))


        def _parse_next_halving_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        next_halving_block_height = _parse_next_halving_block_height(d.pop("next_halving_block_height", UNSET))


        _last_updated = d.pop("last_updated", UNSET)
        last_updated: datetime.datetime | Unset
        if isinstance(_last_updated,  Unset):
            last_updated = UNSET
        else:
            last_updated = isoparse(_last_updated)




        blockchain_statistics_latest_v5_results_object_blockchains_item = cls(
            name=name,
            symbol=symbol,
            slug=slug,
            platform=platform,
            difficulty=difficulty,
            crypto_id=crypto_id,
            consensus_mechanism=consensus_mechanism,
            latest_block_height=latest_block_height,
            latest_block_hash=latest_block_hash,
            latest_block_timestamp=latest_block_timestamp,
            first_block_timestamp=first_block_timestamp,
            num_transactions=num_transactions,
            num_pending_transactions=num_pending_transactions,
            tps_24h=tps_24h,
            hashrate_24h=hashrate_24h,
            block_reward_static=block_reward_static,
            reduction_rate=reduction_rate,
            halving_interval_blocks=halving_interval_blocks,
            next_halving_block_height=next_halving_block_height,
            last_updated=last_updated,
        )


        blockchain_statistics_latest_v5_results_object_blockchains_item.additional_properties = d
        return blockchain_statistics_latest_v5_results_object_blockchains_item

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

from typing import Literal, cast

BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemConsensusMechanism = Literal['proof_of_stake', 'proof_of_work']

BLOCKCHAIN_STATISTICS_LATEST_V5_RESULTS_OBJECT_BLOCKCHAINS_ITEM_CONSENSUS_MECHANISM_VALUES: set[BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemConsensusMechanism] = { 'proof_of_stake', 'proof_of_work',  }

def check_blockchain_statistics_latest_v5_results_object_blockchains_item_consensus_mechanism(value: str) -> BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemConsensusMechanism:
    if value in BLOCKCHAIN_STATISTICS_LATEST_V5_RESULTS_OBJECT_BLOCKCHAINS_ITEM_CONSENSUS_MECHANISM_VALUES:
        return cast(BlockchainStatisticsLatestV5ResultsObjectBlockchainsItemConsensusMechanism, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BLOCKCHAIN_STATISTICS_LATEST_V5_RESULTS_OBJECT_BLOCKCHAINS_ITEM_CONSENSUS_MECHANISM_VALUES!r}")

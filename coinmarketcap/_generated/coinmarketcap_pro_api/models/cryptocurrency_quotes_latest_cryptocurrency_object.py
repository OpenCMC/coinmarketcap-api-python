from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.cryptocurrency_quotes_latest_cryptocurrency_object_tag_object_v2 import CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2
  from ..models.cryptocurrency_quotes_latest_quote_map import CryptocurrencyQuotesLatestQuoteMap
  from ..models.platform_type_0 import PlatformType0





T = TypeVar("T", bound="CryptocurrencyQuotesLatestCryptocurrencyObject")



@_attrs_define
class CryptocurrencyQuotesLatestCryptocurrencyObject:
    """ A cryptocurrency object for each requested.

        Attributes:
            id (int): The unique CoinMarketCap ID for this cryptocurrency. Example: 1.
            name (str): The name of this cryptocurrency. Example: Bitcoin.
            symbol (str): The ticker symbol for this cryptocurrency. Example: BTC.
            slug (str): The web URL friendly shorthand version of this cryptocurrency name. Example: bitcoin.
            last_updated (str): Timestamp (ISO 8601) of the last time this cryptocurrency's market data was updated.
                Example: 2018-06-02T23:59:59.999Z.
            quote (CryptocurrencyQuotesLatestQuoteMap): A map of market quotes in different currency conversions. The
                default map included is USD.
            is_active (int | Unset): 1 if this cryptocurrency has at least 1 active market currently being tracked by the
                platform, otherwise 0. A value of 1 is analogous with `listing_status=active`. Example: 1.
            is_fiat (int | Unset): 1 if this is a fiat Example: 1.
            cmc_rank (int | None | Unset): The cryptocurrency's CoinMarketCap rank by market cap. Example: 5.
            num_market_pairs (int | Unset): The number of active trading pairs available for this cryptocurrency across
                supported exchanges. Example: 500.
            circulating_supply (float | Unset): The approximate number of coins circulating for this cryptocurrency.
                Example: 16950100.
            total_supply (float | Unset): The approximate total amount of coins in existence right now (minus any coins that
                have been verifiably burned). Example: 16950100.
            market_cap_by_total_supply (float | Unset): The market cap by total supply. *This field is only returned if
                requested through the `aux` request parameter.* Example: 158055024432.
            max_supply (float | None | Unset): The expected maximum limit of coins ever to be available for this
                cryptocurrency. Example: 21000000.
            date_added (str | Unset): Timestamp (ISO 8601) of when this cryptocurrency was added to CoinMarketCap. Example:
                2013-04-28T00:00:00.000Z.
            tags (list[CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2 | str] | Unset): Tags associated with this
                cryptocurrency. The v1 endpoint returns tag slugs as strings. The v2 endpoint returns tag objects with `slug`,
                `name` and `category`.
            platform (None | PlatformType0 | Unset): Metadata about the parent cryptocurrency platform this cryptocurrency
                belongs to if it is a token, otherwise null.
            self_reported_circulating_supply (float | None | Unset): The self reported number of coins circulating for this
                cryptocurrency. Example: 16950100.
            self_reported_market_cap (float | None | Unset): The self reported market cap for this cryptocurrency. Example:
                16950100.
            minted_market_cap (float | Unset): The minted market cap for this cryptocurrency. Example: 1802955697670.94.
            infinite_supply (bool | Unset): Whether this cryptocurrency is known to have an infinite supply.
            tvl_ratio (float | None | Unset): Ratio of total value locked to market cap. `null` when TVL is not available.
     """

    id: int
    name: str
    symbol: str
    slug: str
    last_updated: str
    quote: CryptocurrencyQuotesLatestQuoteMap
    is_active: int | Unset = UNSET
    is_fiat: int | Unset = UNSET
    cmc_rank: int | None | Unset = UNSET
    num_market_pairs: int | Unset = UNSET
    circulating_supply: float | Unset = UNSET
    total_supply: float | Unset = UNSET
    market_cap_by_total_supply: float | Unset = UNSET
    max_supply: float | None | Unset = UNSET
    date_added: str | Unset = UNSET
    tags: list[CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2 | str] | Unset = UNSET
    platform: None | PlatformType0 | Unset = UNSET
    self_reported_circulating_supply: float | None | Unset = UNSET
    self_reported_market_cap: float | None | Unset = UNSET
    minted_market_cap: float | Unset = UNSET
    infinite_supply: bool | Unset = UNSET
    tvl_ratio: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cryptocurrency_quotes_latest_cryptocurrency_object_tag_object_v2 import CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2
        from ..models.cryptocurrency_quotes_latest_quote_map import CryptocurrencyQuotesLatestQuoteMap
        from ..models.platform_type_0 import PlatformType0
        id = self.id

        name = self.name

        symbol = self.symbol

        slug = self.slug

        last_updated = self.last_updated

        quote = self.quote.to_dict()

        is_active = self.is_active

        is_fiat = self.is_fiat

        cmc_rank: int | None | Unset
        if isinstance(self.cmc_rank, Unset):
            cmc_rank = UNSET
        else:
            cmc_rank = self.cmc_rank

        num_market_pairs = self.num_market_pairs

        circulating_supply = self.circulating_supply

        total_supply = self.total_supply

        market_cap_by_total_supply = self.market_cap_by_total_supply

        max_supply: float | None | Unset
        if isinstance(self.max_supply, Unset):
            max_supply = UNSET
        else:
            max_supply = self.max_supply

        date_added = self.date_added

        tags: list[dict[str, Any] | str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item: dict[str, Any] | str
                if isinstance(tags_item_data, CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2):
                    tags_item = tags_item_data.to_dict()
                else:
                    tags_item = tags_item_data
                tags.append(tags_item)



        platform: dict[str, Any] | None | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        elif isinstance(self.platform, PlatformType0):
            platform = self.platform.to_dict()
        else:
            platform = self.platform

        self_reported_circulating_supply: float | None | Unset
        if isinstance(self.self_reported_circulating_supply, Unset):
            self_reported_circulating_supply = UNSET
        else:
            self_reported_circulating_supply = self.self_reported_circulating_supply

        self_reported_market_cap: float | None | Unset
        if isinstance(self.self_reported_market_cap, Unset):
            self_reported_market_cap = UNSET
        else:
            self_reported_market_cap = self.self_reported_market_cap

        minted_market_cap = self.minted_market_cap

        infinite_supply = self.infinite_supply

        tvl_ratio: float | None | Unset
        if isinstance(self.tvl_ratio, Unset):
            tvl_ratio = UNSET
        else:
            tvl_ratio = self.tvl_ratio


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "symbol": symbol,
            "slug": slug,
            "last_updated": last_updated,
            "quote": quote,
        })
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if is_fiat is not UNSET:
            field_dict["is_fiat"] = is_fiat
        if cmc_rank is not UNSET:
            field_dict["cmc_rank"] = cmc_rank
        if num_market_pairs is not UNSET:
            field_dict["num_market_pairs"] = num_market_pairs
        if circulating_supply is not UNSET:
            field_dict["circulating_supply"] = circulating_supply
        if total_supply is not UNSET:
            field_dict["total_supply"] = total_supply
        if market_cap_by_total_supply is not UNSET:
            field_dict["market_cap_by_total_supply"] = market_cap_by_total_supply
        if max_supply is not UNSET:
            field_dict["max_supply"] = max_supply
        if date_added is not UNSET:
            field_dict["date_added"] = date_added
        if tags is not UNSET:
            field_dict["tags"] = tags
        if platform is not UNSET:
            field_dict["platform"] = platform
        if self_reported_circulating_supply is not UNSET:
            field_dict["self_reported_circulating_supply"] = self_reported_circulating_supply
        if self_reported_market_cap is not UNSET:
            field_dict["self_reported_market_cap"] = self_reported_market_cap
        if minted_market_cap is not UNSET:
            field_dict["minted_market_cap"] = minted_market_cap
        if infinite_supply is not UNSET:
            field_dict["infinite_supply"] = infinite_supply
        if tvl_ratio is not UNSET:
            field_dict["tvl_ratio"] = tvl_ratio

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cryptocurrency_quotes_latest_cryptocurrency_object_tag_object_v2 import CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2
        from ..models.cryptocurrency_quotes_latest_quote_map import CryptocurrencyQuotesLatestQuoteMap
        from ..models.platform_type_0 import PlatformType0
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        symbol = d.pop("symbol")

        slug = d.pop("slug")

        last_updated = d.pop("last_updated")

        quote = CryptocurrencyQuotesLatestQuoteMap.from_dict(d.pop("quote"))




        is_active = d.pop("is_active", UNSET)

        is_fiat = d.pop("is_fiat", UNSET)

        def _parse_cmc_rank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cmc_rank = _parse_cmc_rank(d.pop("cmc_rank", UNSET))


        num_market_pairs = d.pop("num_market_pairs", UNSET)

        circulating_supply = d.pop("circulating_supply", UNSET)

        total_supply = d.pop("total_supply", UNSET)

        market_cap_by_total_supply = d.pop("market_cap_by_total_supply", UNSET)

        def _parse_max_supply(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_supply = _parse_max_supply(d.pop("max_supply", UNSET))


        date_added = d.pop("date_added", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: list[CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2 | str] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                def _parse_tags_item(data: object) -> CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2 | str:
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        tags_item_tag_object_v_2 = CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2.from_dict(data)



                        return tags_item_tag_object_v_2
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(CryptocurrencyQuotesLatestCryptocurrencyObjectTagObjectV2 | str, data)

                tags_item = _parse_tags_item(tags_item_data)

                tags.append(tags_item)


        def _parse_platform(data: object) -> None | PlatformType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemasplatform_type_0 = PlatformType0.from_dict(data)



                return componentsschemasplatform_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlatformType0 | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))


        def _parse_self_reported_circulating_supply(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        self_reported_circulating_supply = _parse_self_reported_circulating_supply(d.pop("self_reported_circulating_supply", UNSET))


        def _parse_self_reported_market_cap(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        self_reported_market_cap = _parse_self_reported_market_cap(d.pop("self_reported_market_cap", UNSET))


        minted_market_cap = d.pop("minted_market_cap", UNSET)

        infinite_supply = d.pop("infinite_supply", UNSET)

        def _parse_tvl_ratio(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tvl_ratio = _parse_tvl_ratio(d.pop("tvl_ratio", UNSET))


        cryptocurrency_quotes_latest_cryptocurrency_object = cls(
            id=id,
            name=name,
            symbol=symbol,
            slug=slug,
            last_updated=last_updated,
            quote=quote,
            is_active=is_active,
            is_fiat=is_fiat,
            cmc_rank=cmc_rank,
            num_market_pairs=num_market_pairs,
            circulating_supply=circulating_supply,
            total_supply=total_supply,
            market_cap_by_total_supply=market_cap_by_total_supply,
            max_supply=max_supply,
            date_added=date_added,
            tags=tags,
            platform=platform,
            self_reported_circulating_supply=self_reported_circulating_supply,
            self_reported_market_cap=self_reported_market_cap,
            minted_market_cap=minted_market_cap,
            infinite_supply=infinite_supply,
            tvl_ratio=tvl_ratio,
        )


        cryptocurrency_quotes_latest_cryptocurrency_object.additional_properties = d
        return cryptocurrency_quotes_latest_cryptocurrency_object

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.tools_postman_collection_object_auth import ToolsPostmanCollectionObjectAuth
  from ..models.tools_postman_collection_object_info import ToolsPostmanCollectionObjectInfo
  from ..models.tools_postman_collection_object_item_item import ToolsPostmanCollectionObjectItemItem
  from ..models.tools_postman_collection_object_variable_item import ToolsPostmanCollectionObjectVariableItem





T = TypeVar("T", bound="ToolsPostmanCollectionObject")



@_attrs_define
class ToolsPostmanCollectionObject:
    r""" A Postman collection (format v2.1). Import it into Postman as it is.

        Example:
            {'info': {'_postman_id': 'ddf26200-466b-5997-b200-b7e57fc3cdaa', 'name': 'CoinMarketCap Pro API', 'description':
                "Every current Pro API endpoint (deprecated ones are left out), generated from the OpenAPI spec of the
                [CoinMarketCap API documentation](https://coinmarketcap.com/api/documentation/) (spec version 3.0.3).\n\nTo
                start: open the collection's **Variables** tab, paste your API key as the value of `API_KEY` and keep it local
                (in older Postman versions, the **Current value**), then send any request. Get a free key at
                https://coinmarketcap.com/api/dashboard/api-keys/.\n\nEach request sends the same sample values as the SDK code
                examples in the docs. The other parameters are listed but switched off. Endpoints that your plan doesn't include
                return error `1006`.", 'schema': 'https://schema.getpostman.com/json/collection/v2.1.0/collection.json'},
                'auth': {'type': 'apikey', 'apikey': [{'key': 'key', 'value': 'X-CMC_PRO_API_KEY', 'type': 'string'}, {'key':
                'value', 'value': '{{API_KEY}}', 'type': 'string'}, {'key': 'in', 'value': 'header', 'type': 'string'}]},
                'variable': [{'key': 'baseUrl', 'value': 'https://pro-api.coinmarketcap.com', 'type': 'string'}, {'key':
                'API_KEY', 'value': '', 'type': 'string', 'description': 'Your CoinMarketCap Pro API key. Keep it as a local
                value (older Postman: the Current value) so it is not shared.'}], 'item': [{'id':
                '3a4d021e-bb7b-580d-a6b5-b71325170174', 'name': 'Cryptocurrency', 'item': [{'id':
                '3cf610a4-3f59-5782-a9c3-7ddc0b1a6c4b', 'name': 'Cryptocurrency ID Map', 'request': {'method': 'GET', 'header':
                [{'key': 'Accept', 'value': 'application/json'}], 'url': {'raw': '{{baseUrl}}/v1/cryptocurrency/map?limit=10&aux
                =platform,first_historical_data,last_historical_data,is_active,status', 'host': ['{{baseUrl}}'], 'path': ['v1',
                'cryptocurrency', 'map'], 'query': [{'key': 'listing_status', 'value': 'active', 'description': 'Only active
                cryptocurrencies are returned by default. Pass `inactive` to get a list of cryptocurrencies that are no longer
                active. Pass `untracked` to get a list of cryptocurrencies that are listed but do not yet meet methodology
                requirements to have tracked markets available. You may pass one or more comma-separated values.', 'disabled':
                True}, {'key': 'start', 'value': '1', 'description': 'Optionally offset the start (1-based index) of the
                paginated list of items to return.', 'disabled': True}, {'key': 'limit', 'value': '10', 'description':
                'Optionally specify the number of results to return. Use this parameter and the "start" parameter to determine
                your own pagination size.'}, {'key': 'sort', 'value': 'id', 'description': 'What field to sort the list of
                cryptocurrencies by.', 'disabled': True}, {'key': 'symbol', 'value': '', 'description': 'Optionally pass a
                comma-separated list of cryptocurrency symbols to return CoinMarketCap IDs for. If this option is passed, other
                options will be ignored.', 'disabled': True}, {'key': 'aux', 'value':
                'platform,first_historical_data,last_historical_data,is_active,status', 'description': 'Optionally specify a
                comma-separated list of supplemental data fields to return. Pass
                `platform,first_historical_data,last_historical_data,is_active,status` to include all auxiliary fields.'}]}},
                'response': []}]}]}

        Attributes:
            info (ToolsPostmanCollectionObjectInfo | Unset): Name, description and format version of the collection.
            item (list[ToolsPostmanCollectionObjectItemItem] | Unset): Folders of requests, one per API category.
            auth (ToolsPostmanCollectionObjectAuth | Unset): Sends your key in the `X-CMC_PRO_API_KEY` header of every
                request.
            variable (list[ToolsPostmanCollectionObjectVariableItem] | Unset): Collection variables: `baseUrl` and
                `API_KEY`.
     """

    info: ToolsPostmanCollectionObjectInfo | Unset = UNSET
    item: list[ToolsPostmanCollectionObjectItemItem] | Unset = UNSET
    auth: ToolsPostmanCollectionObjectAuth | Unset = UNSET
    variable: list[ToolsPostmanCollectionObjectVariableItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.tools_postman_collection_object_auth import ToolsPostmanCollectionObjectAuth
        from ..models.tools_postman_collection_object_info import ToolsPostmanCollectionObjectInfo
        from ..models.tools_postman_collection_object_item_item import ToolsPostmanCollectionObjectItemItem
        from ..models.tools_postman_collection_object_variable_item import ToolsPostmanCollectionObjectVariableItem
        info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.info, Unset):
            info = self.info.to_dict()

        item: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.item, Unset):
            item = []
            for item_item_data in self.item:
                item_item = item_item_data.to_dict()
                item.append(item_item)



        auth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auth, Unset):
            auth = self.auth.to_dict()

        variable: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.variable, Unset):
            variable = []
            for variable_item_data in self.variable:
                variable_item = variable_item_data.to_dict()
                variable.append(variable_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if info is not UNSET:
            field_dict["info"] = info
        if item is not UNSET:
            field_dict["item"] = item
        if auth is not UNSET:
            field_dict["auth"] = auth
        if variable is not UNSET:
            field_dict["variable"] = variable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tools_postman_collection_object_auth import ToolsPostmanCollectionObjectAuth
        from ..models.tools_postman_collection_object_info import ToolsPostmanCollectionObjectInfo
        from ..models.tools_postman_collection_object_item_item import ToolsPostmanCollectionObjectItemItem
        from ..models.tools_postman_collection_object_variable_item import ToolsPostmanCollectionObjectVariableItem
        d = dict(src_dict)
        _info = d.pop("info", UNSET)
        info: ToolsPostmanCollectionObjectInfo | Unset
        if isinstance(_info,  Unset):
            info = UNSET
        else:
            info = ToolsPostmanCollectionObjectInfo.from_dict(_info)




        _item = d.pop("item", UNSET)
        item: list[ToolsPostmanCollectionObjectItemItem] | Unset = UNSET
        if _item is not UNSET:
            item = []
            for item_item_data in _item:
                item_item = ToolsPostmanCollectionObjectItemItem.from_dict(item_item_data)



                item.append(item_item)


        _auth = d.pop("auth", UNSET)
        auth: ToolsPostmanCollectionObjectAuth | Unset
        if isinstance(_auth,  Unset):
            auth = UNSET
        else:
            auth = ToolsPostmanCollectionObjectAuth.from_dict(_auth)




        _variable = d.pop("variable", UNSET)
        variable: list[ToolsPostmanCollectionObjectVariableItem] | Unset = UNSET
        if _variable is not UNSET:
            variable = []
            for variable_item_data in _variable:
                variable_item = ToolsPostmanCollectionObjectVariableItem.from_dict(variable_item_data)



                variable.append(variable_item)


        tools_postman_collection_object = cls(
            info=info,
            item=item,
            auth=auth,
            variable=variable,
        )


        tools_postman_collection_object.additional_properties = d
        return tools_postman_collection_object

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

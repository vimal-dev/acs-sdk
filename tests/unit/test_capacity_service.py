import asyncio
from unittest.mock import AsyncMock, Mock

from acs_sdk.acs import ApacheCloudStack
from acs_sdk.schemas.request.capacity import ListCapacityRequest
from acs_sdk.services.capacity import Capacity

RESPONSE = {
    "listcapacityresponse": {
        "count": 1,
        "capacity": [{"type": 0, "name": "MEMORY", "percentused": "42.5"}],
    }
}


def test_capacity_list_parses_list_response():
    mock_client = Mock()
    mock_client.call.return_value = RESPONSE

    payload = ListCapacityRequest(type=0)
    response = Capacity(client=mock_client).list(payload)

    assert response.data == [{"type": 0, "name": "MEMORY", "percentused": "42.5"}]
    assert response.count == 1
    mock_client.call.assert_called_once_with("listCapacity", {"page": 1, "pagesize": 50, "type": 0})


def test_capacity_list_async_parses_list_response():
    mock_client = Mock()
    mock_client.call_async = AsyncMock(return_value=RESPONSE)

    payload = ListCapacityRequest(zoneId="zone-1")
    response = asyncio.run(Capacity(client=mock_client).list_async(payload))

    assert response.data == [{"type": 0, "name": "MEMORY", "percentused": "42.5"}]
    assert response.count == 1
    mock_client.call_async.assert_called_once_with(
        "listCapacity", {"page": 1, "pagesize": 50, "zoneid": "zone-1"}
    )


def test_capacity_service_is_registered(config):
    assert isinstance(ApacheCloudStack(config).capacity, Capacity)

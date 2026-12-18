import asyncio
from unittest.mock import AsyncMock, Mock

from acs_sdk.schemas.request.resource_limit import (
    ListResourceLimitsRequest,
    ResourceType,
    UpdateResourceLimitRequest,
)
from acs_sdk.services.resource_limit import ResourceLimit


LIMIT_VM = {
    "account": "admin",
    "domainid": "dom-1",
    "domain": "ROOT",
    "max": 20,
    "resourcetype": "0",
    "resourcetypename": "user_vm",
}


# ---------------------------------------------------------------------------
# list
# ---------------------------------------------------------------------------


def test_resource_limit_list_parses_list_response():
    mock_client = Mock()
    mock_client.call.return_value = {
        "listresourcelimitsresponse": {"resourcelimit": [LIMIT_VM], "count": 1},
    }

    service = ResourceLimit(client=mock_client)
    payload = ListResourceLimitsRequest(resourceType=ResourceType.USER_VM)
    response = service.list(payload)

    assert response.data == [LIMIT_VM]
    assert response.count == 1
    mock_client.call.assert_called_once_with(
        "listResourceLimits", payload.model_dump(exclude_none=True)
    )


def test_resource_limit_list_async_parses_list_response():
    mock_client = Mock()
    mock_client.call_async = AsyncMock(
        return_value={"listresourcelimitsresponse": {"resourcelimit": [LIMIT_VM], "count": 1}}
    )

    service = ResourceLimit(client=mock_client)
    payload = ListResourceLimitsRequest(account="admin", domainId="dom-1")
    response = asyncio.run(service.list_async(payload))

    assert response.data == [LIMIT_VM]
    assert response.count == 1
    mock_client.call_async.assert_called_once_with(
        "listResourceLimits", payload.model_dump(exclude_none=True)
    )


# ---------------------------------------------------------------------------
# update
# ---------------------------------------------------------------------------


def test_resource_limit_update_parses_response():
    updated = {**LIMIT_VM, "max": 50}
    mock_client = Mock()
    mock_client.call.return_value = {
        "updateresourcelimitresponse": {"resourcelimit": updated},
    }

    service = ResourceLimit(client=mock_client)
    payload = UpdateResourceLimitRequest(
        resourceType=ResourceType.USER_VM, account="admin", domainId="dom-1", max=50
    )
    response = service.update(payload)

    assert response.data == updated
    mock_client.call.assert_called_once_with(
        "updateResourceLimit",
        {"resourcetype": 0, "account": "admin", "domainid": "dom-1", "max": 50},
    )


def test_resource_limit_update_async_parses_response():
    updated = {**LIMIT_VM, "max": -1}
    mock_client = Mock()
    mock_client.call_async = AsyncMock(
        return_value={"updateresourcelimitresponse": {"resourcelimit": updated}}
    )

    service = ResourceLimit(client=mock_client)
    payload = UpdateResourceLimitRequest(resourceType=ResourceType.USER_VM, max=-1)
    response = asyncio.run(service.update_async(payload))

    assert response.data == updated
    mock_client.call_async.assert_called_once_with(
        "updateResourceLimit", {"resourcetype": 0, "max": -1}
    )

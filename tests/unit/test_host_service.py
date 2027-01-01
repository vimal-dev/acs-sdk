import asyncio
from unittest.mock import AsyncMock, Mock

import pytest

from acs_sdk.acs import ApacheCloudStack
from acs_sdk.schemas.request.host import (
    FindHostsForMigrationRequest,
    ListDedicatedHostsRequest,
    ListHostHAProvidersRequest,
    ListHostHAResourcesRequest,
    ListHostsRequest,
    ListHostTagsRequest,
)
from acs_sdk.services.host import Host

PAGE = {"page": 1, "pagesize": 50}

# method, payload, command, expected params, envelope, entity, item
CASES = [
    pytest.param(
        "list",
        ListHostsRequest(type="Routing"),
        "listHosts",
        {**PAGE, "type": "Routing"},
        "listhostsresponse",
        "host",
        {"id": "host-1", "name": "kvm-1"},
        id="list",
    ),
    pytest.param(
        "find_for_migration",
        FindHostsForMigrationRequest(virtualMachineId="vm-1"),
        "findHostsForMigration",
        {**PAGE, "virtualmachineid": "vm-1"},
        "findhostsformigrationresponse",
        "host",
        {"id": "host-1", "suitableformigration": True, "requiresStorageMotion": False},
        id="find_for_migration",
    ),
    pytest.param(
        "list_dedicated",
        ListDedicatedHostsRequest(hostId="host-1"),
        "listDedicatedHosts",
        {**PAGE, "hostid": "host-1"},
        "listdedicatedhostsresponse",
        "dedicatedhost",
        {"id": "ded-1", "hostid": "host-1"},
        id="list_dedicated",
    ),
    pytest.param(
        "list_ha_providers",
        ListHostHAProvidersRequest(hypervisor="KVM"),
        "listHostHAProviders",
        {"hypervisor": "KVM"},
        "listhosthaprovidersresponse",
        "haprovider",
        {"haprovider": "kvmhaprovider"},
        id="list_ha_providers",
    ),
    pytest.param(
        "list_ha_resources",
        ListHostHAResourcesRequest(hostId="host-1"),
        "listHostHAResources",
        {"hostid": "host-1"},
        "listhostharesourcesresponse",
        "hostha",
        {"hostid": "host-1", "haenable": True, "hastate": "Available"},
        id="list_ha_resources",
    ),
    pytest.param(
        "list_tags",
        ListHostTagsRequest(),
        "listHostTags",
        PAGE,
        "listhosttagsresponse",
        "hosttag",
        {"hostid": 1, "name": "ssd", "isimplicit": False},
        id="list_tags",
    ),
]


@pytest.mark.parametrize("method,payload,command,params,envelope,entity,item", CASES)
def test_host_service_sync(method, payload, command, params, envelope, entity, item):
    mock_client = Mock()
    mock_client.call.return_value = {envelope: {"count": 1, entity: [item]}}

    response = getattr(Host(client=mock_client), method)(payload)

    assert response.data == [item]
    assert response.count == 1
    mock_client.call.assert_called_once_with(command, params)


@pytest.mark.parametrize("method,payload,command,params,envelope,entity,item", CASES)
def test_host_service_async(method, payload, command, params, envelope, entity, item):
    mock_client = Mock()
    mock_client.call_async = AsyncMock(return_value={envelope: {"count": 1, entity: [item]}})

    response = asyncio.run(getattr(Host(client=mock_client), f"{method}_async")(payload))

    assert response.data == [item]
    assert response.count == 1
    mock_client.call_async.assert_called_once_with(command, params)


def test_host_service_is_registered(config):
    assert isinstance(ApacheCloudStack(config).host, Host)

import asyncio
from unittest.mock import AsyncMock, Mock

import pytest

from acs_sdk.acs import ApacheCloudStack
from acs_sdk.schemas.request.gpu import (
    DiscoverGpuDevicesRequest,
    ListGpuCardsRequest,
    ListGpuDevicesRequest,
    ListVgpuProfilesRequest,
)
from acs_sdk.services.gpu import Gpu

PAGE = {"page": 1, "pagesize": 50}

# method, payload, command, expected params, envelope, entity, item
CASES = [
    pytest.param(
        "discover_devices",
        DiscoverGpuDevicesRequest(id="host-1"),
        "discoverGpuDevices",
        {**PAGE, "id": "host-1"},
        "discovergpudevicesresponse",
        "gpudevice",
        {"id": "dev-1", "hostid": "host-1", "busaddress": "0000:01:00.0"},
        id="discover_devices",
    ),
    pytest.param(
        "list_cards",
        ListGpuCardsRequest(vendorId="10de"),
        "listGpuCards",
        {**PAGE, "vendorid": "10de"},
        "listgpucardsresponse",
        "gpucard",
        {"id": "card-1", "vendorid": "10de"},
        id="list_cards",
    ),
    pytest.param(
        "list_devices",
        ListGpuDevicesRequest(virtualMachineId="vm-1"),
        "listGpuDevices",
        {**PAGE, "virtualmachineid": "vm-1"},
        "listgpudevicesresponse",
        "gpudevice",
        {"id": "dev-1", "virtualmachineid": "vm-1"},
        id="list_devices",
    ),
    pytest.param(
        "list_vgpu_profiles",
        ListVgpuProfilesRequest(gpuCardId="card-1"),
        "listVgpuProfiles",
        {**PAGE, "gpucardid": "card-1"},
        "listvgpuprofilesresponse",
        "vgpuprofile",
        {"id": "profile-1", "gpucardid": "card-1"},
        id="list_vgpu_profiles",
    ),
]


@pytest.mark.parametrize("method,payload,command,params,envelope,entity,item", CASES)
def test_gpu_service_sync(method, payload, command, params, envelope, entity, item):
    mock_client = Mock()
    mock_client.call.return_value = {envelope: {"count": 1, entity: [item]}}

    response = getattr(Gpu(client=mock_client), method)(payload)

    assert response.data == [item]
    assert response.count == 1
    mock_client.call.assert_called_once_with(command, params)


@pytest.mark.parametrize("method,payload,command,params,envelope,entity,item", CASES)
def test_gpu_service_async(method, payload, command, params, envelope, entity, item):
    mock_client = Mock()
    mock_client.call_async = AsyncMock(return_value={envelope: {"count": 1, entity: [item]}})

    response = asyncio.run(getattr(Gpu(client=mock_client), f"{method}_async")(payload))

    assert response.data == [item]
    assert response.count == 1
    mock_client.call_async.assert_called_once_with(command, params)


def test_gpu_service_is_registered(config):
    assert isinstance(ApacheCloudStack(config).gpu, Gpu)

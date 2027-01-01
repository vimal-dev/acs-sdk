import pytest
from pydantic import ValidationError

from acs_sdk.schemas.request.gpu import (
    DiscoverGpuDevicesRequest,
    ListGpuCardsRequest,
    ListGpuDevicesRequest,
    ListVgpuProfilesRequest,
)

PAGE = {"page": 1, "pagesize": 50}


def test_discover_gpu_devices_requires_host_id():
    with pytest.raises(ValidationError):
        DiscoverGpuDevicesRequest()


@pytest.mark.parametrize(
    "request_class", [ListGpuCardsRequest, ListGpuDevicesRequest, ListVgpuProfilesRequest]
)
def test_list_requests_defaults(request_class):
    assert request_class().model_dump(exclude_none=True) == PAGE


@pytest.mark.parametrize(
    "request_class,fields",
    [
        (
            ListGpuCardsRequest,
            {
                "activeOnly": False,
                "deviceId": "2331",
                "deviceName": "H100",
                "id": "card-1",
                "keyword": "h100",
                "vendorId": "10de",
                "vendorName": "NVIDIA",
            },
        ),
        (
            ListGpuDevicesRequest,
            {
                "gpuCardId": "card-1",
                "hostId": "host-1",
                "id": "dev-1",
                "vgpuProfileId": "profile-1",
                "virtualMachineId": "vm-1",
            },
        ),
        (
            ListVgpuProfilesRequest,
            {"activeOnly": True, "gpuCardId": "card-1", "id": "profile-1", "name": "passthrough"},
        ),
    ],
)
def test_aliases_serialize_to_lowercase(request_class, fields):
    expected = {**PAGE, **{name.lower(): value for name, value in fields.items()}}
    assert request_class(**fields).model_dump(exclude_none=True) == expected

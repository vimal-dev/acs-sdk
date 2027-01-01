import pytest
from pydantic import ValidationError

from acs_sdk.schemas.request.capacity import ListCapacityRequest


def test_list_capacity_defaults():
    assert ListCapacityRequest().model_dump(exclude_none=True) == {"page": 1, "pagesize": 50}


def test_list_capacity_aliases_serialize_to_lowercase():
    req = ListCapacityRequest(
        clusterId="c-1", fetchLatest=True, podId="p-1", sortBy="usage", zoneId="z-1", type=90
    )
    assert req.model_dump(exclude_none=True) == {
        "page": 1,
        "pagesize": 50,
        "clusterid": "c-1",
        "fetchlatest": True,
        "podid": "p-1",
        "sortby": "usage",
        "zoneid": "z-1",
        "type": 90,
    }


def test_list_capacity_non_integer_type_raises():
    with pytest.raises(ValidationError):
        ListCapacityRequest(type="memory")

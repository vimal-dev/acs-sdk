import pytest
from pydantic import ValidationError

from acs_sdk.schemas.request.resource_limit import (
    ListResourceLimitsRequest,
    ResourceType,
    UpdateResourceLimitRequest,
)


# ---------------------------------------------------------------------------
# ListResourceLimitsRequest
# ---------------------------------------------------------------------------


def test_list_resource_limits_defaults():
    dumped = ListResourceLimitsRequest().model_dump(exclude_none=True)
    assert dumped == {"page": 1, "pagesize": 50, "isrecursive": False, "listall": False}


def test_list_resource_limits_aliases_serialize():
    req = ListResourceLimitsRequest(
        account="admin",
        domainId="dom-1",
        id=7,
        isRecursive=True,
        listAll=True,
        projectId="proj-1",
        resourceType=ResourceType.CPU,
        resourceTypeName="cpu",
        tag="gold",
        topOnly=True,
    )
    dumped = req.model_dump(exclude_none=True)
    assert dumped["account"] == "admin"
    assert dumped["domainid"] == "dom-1"
    assert dumped["id"] == 7
    assert dumped["isrecursive"] is True
    assert dumped["listall"] is True
    assert dumped["projectid"] == "proj-1"
    assert dumped["resourcetype"] == 8
    assert dumped["resourcetypename"] == "cpu"
    assert dumped["tag"] == "gold"
    assert dumped["toponly"] is True


def test_list_resource_limits_accepts_plain_int_resource_type():
    req = ListResourceLimitsRequest(resourceType=11)
    assert req.model_dump(exclude_none=True)["resourcetype"] == 11


def test_list_resource_limits_invalid_resource_type_raises():
    with pytest.raises(ValidationError):
        ListResourceLimitsRequest(resourceType=12)


# ---------------------------------------------------------------------------
# UpdateResourceLimitRequest
# ---------------------------------------------------------------------------


def test_update_resource_limit_required_field_serializes():
    req = UpdateResourceLimitRequest(resourceType=ResourceType.PUBLIC_IP)
    assert req.model_dump(exclude_none=True) == {"resourcetype": 1}


def test_update_resource_limit_all_fields_serialize():
    req = UpdateResourceLimitRequest(
        resourceType=ResourceType.MEMORY,
        account="admin",
        domainId="dom-1",
        max=4096,
        projectId="proj-1",
        tag="gold",
    )
    assert req.model_dump(exclude_none=True) == {
        "resourcetype": 9,
        "account": "admin",
        "domainid": "dom-1",
        "max": 4096,
        "projectid": "proj-1",
        "tag": "gold",
    }


def test_update_resource_limit_unlimited_max_allowed():
    req = UpdateResourceLimitRequest(resourceType=ResourceType.VOLUME, max=-1)
    assert req.model_dump(exclude_none=True)["max"] == -1


def test_update_resource_limit_max_below_minus_one_raises():
    with pytest.raises(ValidationError):
        UpdateResourceLimitRequest(resourceType=ResourceType.VOLUME, max=-2)


def test_update_resource_limit_missing_resource_type_raises():
    with pytest.raises(ValidationError):
        UpdateResourceLimitRequest()


def test_update_resource_limit_invalid_resource_type_raises():
    with pytest.raises(ValidationError):
        UpdateResourceLimitRequest(resourceType=99)

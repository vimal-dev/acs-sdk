import pytest
from pydantic import ValidationError

from acs_sdk.schemas.request.host import (
    FindHostsForMigrationRequest,
    ListDedicatedHostsRequest,
    ListHostHAProvidersRequest,
    ListHostHAResourcesRequest,
    ListHostsRequest,
)


def test_find_hosts_for_migration_requires_virtual_machine_id():
    with pytest.raises(ValidationError):
        FindHostsForMigrationRequest()


def test_list_host_ha_providers_requires_hypervisor():
    with pytest.raises(ValidationError):
        ListHostHAProvidersRequest()


def test_list_host_ha_resources_sends_no_pagination():
    assert ListHostHAResourcesRequest().model_dump(exclude_none=True) == {}


def test_list_dedicated_hosts_aliases_serialize_to_lowercase():
    req = ListDedicatedHostsRequest(
        account="acct", domainId="dom-1", affinityGroupId="ag-1", hostId="host-1"
    )
    assert req.model_dump(exclude_none=True) == {
        "page": 1,
        "pagesize": 50,
        "account": "acct",
        "domainid": "dom-1",
        "affinitygroupid": "ag-1",
        "hostid": "host-1",
    }


def test_list_hosts_defaults():
    assert ListHostsRequest().model_dump(exclude_none=True) == {"page": 1, "pagesize": 50}


def test_list_hosts_aliases_serialize_to_lowercase():
    req = ListHostsRequest(
        clusterId="c-1",
        haHost=False,
        managementServerId="ms-1",
        outOfBandManagementEnabled=True,
        outOfBandManagementPowerState="On",
        podId="p-1",
        resourceState="Enabled",
        storageAccessGroup="sag",
        virtualMachineId="vm-1",
        zoneId="z-1",
    )
    assert req.model_dump(exclude_none=True) == {
        "page": 1,
        "pagesize": 50,
        "clusterid": "c-1",
        "hahost": False,
        "managementserverid": "ms-1",
        "outofbandmanagementenabled": True,
        "outofbandmanagementpowerstate": "On",
        "podid": "p-1",
        "resourcestate": "Enabled",
        "storageaccessgroup": "sag",
        "virtualmachineid": "vm-1",
        "zoneid": "z-1",
    }

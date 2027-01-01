# schemas/request/host.py
from typing import Optional

from pydantic import Field

from acs_sdk.schemas.request.base import APIRequest, PaginationMixin


class FindHostsForMigrationRequest(APIRequest, PaginationMixin):
    virtualmachineid: str = Field(
        ...,
        alias="virtualMachineId",
        description="Find hosts to which this VM can be migrated and flag the hosts with enough "
        "CPU/RAM to host the VM",
    )
    keyword: Optional[str] = Field(None, description="List by keyword")


class ListDedicatedHostsRequest(APIRequest, PaginationMixin):
    account: Optional[str] = Field(
        None,
        description="The name of the account associated with the host. Must be used with domainId.",
    )
    affinitygroupid: Optional[str] = Field(
        None, alias="affinityGroupId", description="List dedicated hosts by affinity group"
    )
    domainid: Optional[str] = Field(
        None, alias="domainId", description="The ID of the domain associated with the host"
    )
    hostid: Optional[str] = Field(None, alias="hostId", description="The ID of the host")
    keyword: Optional[str] = Field(None, description="List by keyword")


class ListHostHAProvidersRequest(APIRequest):
    hypervisor: str = Field(
        ..., description="Hypervisor type of the resource. CloudStack supports KVM and Simulator."
    )


class ListHostHAResourcesRequest(APIRequest):
    hostid: Optional[str] = Field(None, alias="hostId", description="List by host ID")


class ListHostTagsRequest(APIRequest, PaginationMixin):
    keyword: Optional[str] = Field(None, description="List by keyword")


class ListHostsRequest(APIRequest, PaginationMixin):
    arch: Optional[str] = Field(None, description="CPU arch of the host")
    clusterid: Optional[str] = Field(
        None, alias="clusterId", description="Lists hosts existing in particular cluster"
    )
    details: Optional[str] = Field(
        None,
        description="Comma separated list of host details requested, value can be a list of "
        "[min, all, capacity, events, stats]",
    )
    hahost: Optional[bool] = Field(
        None, alias="haHost", description="If true, list only hosts dedicated to HA"
    )
    hypervisor: Optional[str] = Field(
        None,
        description="Hypervisor type of host: XenServer, KVM, VMware, Hyperv, BareMetal, Simulator",
    )
    id: Optional[str] = Field(None, description="The ID of the host")
    keyword: Optional[str] = Field(None, description="List by keyword")
    managementserverid: Optional[str] = Field(
        None, alias="managementServerId", description="The ID of the management server"
    )
    name: Optional[str] = Field(None, description="The name of the host")
    outofbandmanagementenabled: Optional[bool] = Field(
        None,
        alias="outOfBandManagementEnabled",
        description="List hosts for which out-of-band management is enabled",
    )
    outofbandmanagementpowerstate: Optional[str] = Field(
        None,
        alias="outOfBandManagementPowerState",
        description="List hosts by its out-of-band management interface's power state. "
        "Its value can be one of [On, Off, Unknown]",
    )
    podid: Optional[str] = Field(None, alias="podId", description="The pod ID for the host")
    resourcestate: Optional[str] = Field(
        None,
        alias="resourceState",
        description="List hosts by resource state, as determined by the admin of the host. "
        "Value can be one of [Enabled, Disabled, Unmanaged, PrepareForMaintenance, "
        "ErrorInMaintenance, Maintenance, Error]",
    )
    state: Optional[str] = Field(None, description="The state of the host")
    storageaccessgroup: Optional[str] = Field(
        None, alias="storageAccessGroup", description="The name of the storage access group"
    )
    type: Optional[str] = Field(None, description="The host type")
    virtualmachineid: Optional[str] = Field(
        None,
        alias="virtualMachineId",
        description="Lists hosts in the same cluster as this VM and flag hosts with enough "
        "CPU/RAM to host this VM",
    )
    zoneid: Optional[str] = Field(None, alias="zoneId", description="The zone ID for the host")

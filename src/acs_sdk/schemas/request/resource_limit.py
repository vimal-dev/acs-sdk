# schemas/request/resource_limit.py
from enum import IntEnum
from typing import Optional

from pydantic import Field

from acs_sdk.schemas.request.base import APIRequest, PaginationMixin


# ---------------------------------------------------------------------------
# Enums
# ---------------------------------------------------------------------------


class ResourceType(IntEnum):
    USER_VM = 0
    PUBLIC_IP = 1
    VOLUME = 2
    SNAPSHOT = 3
    TEMPLATE = 4
    PROJECT = 5
    NETWORK = 6
    VPC = 7
    CPU = 8
    MEMORY = 9
    PRIMARY_STORAGE = 10
    SECONDARY_STORAGE = 11


# ---------------------------------------------------------------------------
# Requests
# ---------------------------------------------------------------------------


class ListResourceLimitsRequest(APIRequest, PaginationMixin):
    account: Optional[str] = Field(
        None, description="List resources by account. Must be used with the domainId parameter."
    )
    domainid: Optional[str] = Field(
        None, alias="domainId", description="List only resources belonging to the domain specified"
    )
    id: Optional[int] = Field(None, description="Lists resource limits by ID.")
    isrecursive: Optional[bool] = Field(
        False,
        alias="isRecursive",
        description="Defaults to false, but if true, lists all resources from the parent specified by the domainId till leaves.",
    )
    keyword: Optional[str] = Field(None, description="List by keyword")
    listall: Optional[bool] = Field(
        False,
        alias="listAll",
        description="If set to false, list only resources belonging to the command's caller; if set to true - list resources that the caller is authorized to see.",
    )
    projectid: Optional[str] = Field(
        None,
        alias="projectId",
        description="List objects by project; if projectid=-1 lists All VMs",
    )
    resourcetype: Optional[ResourceType] = Field(
        None,
        alias="resourceType",
        description="Type of resource (0-11). See ResourceType for the meaning of each value.",
    )
    resourcetypename: Optional[str] = Field(
        None,
        alias="resourceTypeName",
        description="Type of resource by name, e.g. user_vm, public_ip, volume, snapshot, template, project, network, vpc, cpu, memory, primary_storage, secondary_storage.",
    )
    tag: Optional[str] = Field(None, description="Tag for the resource type")
    toponly: Optional[bool] = Field(
        None,
        alias="topOnly",
        description="If set to true, only resource limits without tags are returned. Ignored when tag is passed.",
    )


class UpdateResourceLimitRequest(APIRequest):
    resourcetype: ResourceType = Field(
        ...,
        alias="resourceType",
        description="Type of resource to update (0-11). See ResourceType for the meaning of each value.",
    )
    account: Optional[str] = Field(
        None,
        description="Update resource for a specified account. Must be used with the domainId parameter.",
    )
    domainid: Optional[str] = Field(
        None,
        alias="domainId",
        description="Update resource limits for all accounts in specified domain. If used with the account parameter, updates resource limits for a specified account in specified domain.",
    )
    max: Optional[int] = Field(
        None, ge=-1, description="Maximum resource limit. -1 means unlimited."
    )
    projectid: Optional[str] = Field(
        None, alias="projectId", description="Update resource limits for project"
    )
    tag: Optional[str] = Field(None, description="Tag for the resource type")

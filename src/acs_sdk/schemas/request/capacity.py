# schemas/request/capacity.py
from typing import Optional

from pydantic import Field

from acs_sdk.schemas.request.base import APIRequest, PaginationMixin


class ListCapacityRequest(APIRequest, PaginationMixin):
    clusterid: Optional[str] = Field(
        None, alias="clusterId", description="Lists capacity by the cluster ID"
    )
    fetchlatest: Optional[bool] = Field(
        None, alias="fetchLatest", description="Recalculate capacities and fetch the latest"
    )
    keyword: Optional[str] = Field(None, description="List by keyword")
    podid: Optional[str] = Field(None, alias="podId", description="Lists capacity by the pod ID")
    sortby: Optional[str] = Field(
        None, alias="sortBy", description="Sort the results. Available values: Usage"
    )
    tag: Optional[str] = Field(None, description="Tag for the resource type")
    type: Optional[int] = Field(
        None,
        description="Lists capacity by type: 0=memory, 1=CPU, 2=storage, 3=storage allocated, "
        "4=virtual network public IP, 5=private IP, 6=secondary storage, 7=VLAN, "
        "8=direct attached public IP, 9=local storage, 19=GPU, 90=CPU core",
    )
    zoneid: Optional[str] = Field(None, alias="zoneId", description="Lists capacity by the zone ID")

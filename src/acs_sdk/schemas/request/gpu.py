# schemas/request/gpu.py
from typing import Optional

from pydantic import Field

from acs_sdk.schemas.request.base import APIRequest, PaginationMixin


class DiscoverGpuDevicesRequest(APIRequest, PaginationMixin):
    id: str = Field(..., description="ID of the host to discover GPU devices on")
    keyword: Optional[str] = Field(None, description="List by keyword")


class ListGpuCardsRequest(APIRequest, PaginationMixin):
    activeonly: Optional[bool] = Field(
        None,
        alias="activeOnly",
        description="If true, only GPU cards which have a device will be listed. "
        "If false, all GPU cards will be listed.",
    )
    deviceid: Optional[str] = Field(None, alias="deviceId", description="Device ID of the GPU card")
    devicename: Optional[str] = Field(
        None, alias="deviceName", description="Device name of the GPU card"
    )
    id: Optional[str] = Field(None, description="ID of the GPU card")
    keyword: Optional[str] = Field(None, description="List by keyword")
    vendorid: Optional[str] = Field(None, alias="vendorId", description="Vendor ID of the GPU card")
    vendorname: Optional[str] = Field(
        None, alias="vendorName", description="Vendor name of the GPU card"
    )


class ListGpuDevicesRequest(APIRequest, PaginationMixin):
    gpucardid: Optional[str] = Field(
        None,
        alias="gpuCardId",
        description="The GPU card ID associated with the GPU device (root admin only)",
    )
    hostid: Optional[str] = Field(
        None,
        alias="hostId",
        description="The host ID where the GPU device is attached (root admin only)",
    )
    id: Optional[str] = Field(None, description="ID of the GPU device (root admin only)")
    keyword: Optional[str] = Field(None, description="List by keyword")
    vgpuprofileid: Optional[str] = Field(
        None,
        alias="vgpuProfileId",
        description="The vGPU profile ID assigned to the GPU device (root admin only)",
    )
    virtualmachineid: Optional[str] = Field(
        None,
        alias="virtualMachineId",
        description="The virtual machine ID to which the GPU device is allocated",
    )


class ListVgpuProfilesRequest(APIRequest, PaginationMixin):
    activeonly: Optional[bool] = Field(
        None,
        alias="activeOnly",
        description="If true, only vGPU profiles which have a device will be listed. "
        "If false, all vGPU profiles will be listed.",
    )
    gpucardid: Optional[str] = Field(
        None, alias="gpuCardId", description="The GPU card ID associated with the vGPU profile"
    )
    id: Optional[str] = Field(None, description="ID of the vGPU profile")
    keyword: Optional[str] = Field(None, description="List by keyword")
    name: Optional[str] = Field(None, description="Name of the vGPU profile")

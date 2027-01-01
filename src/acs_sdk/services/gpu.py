# services/gpu.py
from typing import Dict, List

from acs_sdk.schemas.request.gpu import (
    DiscoverGpuDevicesRequest,
    ListGpuCardsRequest,
    ListGpuDevicesRequest,
    ListVgpuProfilesRequest,
)

from .base import BaseService
from ..schemas.response.base import APIResponse


class Gpu(BaseService):
    """Service class for querying GPU resources in Apache CloudStack."""

    def discover_devices(self, payload: DiscoverGpuDevicesRequest) -> APIResponse[List[Dict]]:
        """Discover the GPU devices available on a host."""
        return self._execute(
            "discoverGpuDevices",
            payload,
            envelope="discovergpudevicesresponse",
            entity="gpudevice",
        )

    async def discover_devices_async(
        self, payload: DiscoverGpuDevicesRequest
    ) -> APIResponse[List[Dict]]:
        """Asynchronously discover the GPU devices available on a host."""
        return await self._execute_async(
            "discoverGpuDevices",
            payload,
            envelope="discovergpudevicesresponse",
            entity="gpudevice",
        )

    def list_cards(self, payload: ListGpuCardsRequest) -> APIResponse[List[Dict]]:
        """List GPU cards."""
        return self._execute(
            "listGpuCards",
            payload,
            envelope="listgpucardsresponse",
            entity="gpucard",
        )

    async def list_cards_async(self, payload: ListGpuCardsRequest) -> APIResponse[List[Dict]]:
        """Asynchronously list GPU cards."""
        return await self._execute_async(
            "listGpuCards",
            payload,
            envelope="listgpucardsresponse",
            entity="gpucard",
        )

    def list_devices(self, payload: ListGpuDevicesRequest) -> APIResponse[List[Dict]]:
        """List GPU devices."""
        return self._execute(
            "listGpuDevices",
            payload,
            envelope="listgpudevicesresponse",
            entity="gpudevice",
        )

    async def list_devices_async(self, payload: ListGpuDevicesRequest) -> APIResponse[List[Dict]]:
        """Asynchronously list GPU devices."""
        return await self._execute_async(
            "listGpuDevices",
            payload,
            envelope="listgpudevicesresponse",
            entity="gpudevice",
        )

    def list_vgpu_profiles(self, payload: ListVgpuProfilesRequest) -> APIResponse[List[Dict]]:
        """List vGPU profiles."""
        return self._execute(
            "listVgpuProfiles",
            payload,
            envelope="listvgpuprofilesresponse",
            entity="vgpuprofile",
        )

    async def list_vgpu_profiles_async(
        self, payload: ListVgpuProfilesRequest
    ) -> APIResponse[List[Dict]]:
        """Asynchronously list vGPU profiles."""
        return await self._execute_async(
            "listVgpuProfiles",
            payload,
            envelope="listvgpuprofilesresponse",
            entity="vgpuprofile",
        )

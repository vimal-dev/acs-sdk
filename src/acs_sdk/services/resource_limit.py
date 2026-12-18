# services/resource_limit.py
from typing import Dict, List

from acs_sdk.schemas.request.resource_limit import (
    ListResourceLimitsRequest,
    UpdateResourceLimitRequest,
)

from .base import BaseService
from ..schemas.response.base import APIResponse


class ResourceLimit(BaseService):
    def list(self, payload: ListResourceLimitsRequest) -> APIResponse[List[Dict]]:
        """List resource limits."""
        return self._execute(
            "listResourceLimits",
            payload,
            envelope="listresourcelimitsresponse",
            entity="resourcelimit",
        )

    async def list_async(self, payload: ListResourceLimitsRequest) -> APIResponse[List[Dict]]:
        """Asynchronously list resource limits."""
        return await self._execute_async(
            "listResourceLimits",
            payload,
            envelope="listresourcelimitsresponse",
            entity="resourcelimit",
        )

    def update(self, payload: UpdateResourceLimitRequest) -> APIResponse[Dict]:
        """Update a resource limit for an account, domain or project."""
        return self._execute(
            "updateResourceLimit",
            payload,
            envelope="updateresourcelimitresponse",
            entity="resourcelimit",
        )

    async def update_async(self, payload: UpdateResourceLimitRequest) -> APIResponse[Dict]:
        """Asynchronously update a resource limit for an account, domain or project."""
        return await self._execute_async(
            "updateResourceLimit",
            payload,
            envelope="updateresourcelimitresponse",
            entity="resourcelimit",
        )

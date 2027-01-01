# services/capacity.py
from typing import Dict, List

from acs_sdk.schemas.request.capacity import ListCapacityRequest

from .base import BaseService
from ..schemas.response.base import APIResponse


class Capacity(BaseService):
    """Service class for querying system capacity in Apache CloudStack."""

    def list(self, payload: ListCapacityRequest) -> APIResponse[List[Dict]]:
        """List all the system wide capacities."""
        return self._execute(
            "listCapacity",
            payload,
            envelope="listcapacityresponse",
            entity="capacity",
        )

    async def list_async(self, payload: ListCapacityRequest) -> APIResponse[List[Dict]]:
        """Asynchronously list all the system wide capacities."""
        return await self._execute_async(
            "listCapacity",
            payload,
            envelope="listcapacityresponse",
            entity="capacity",
        )

# services/host.py
from typing import Dict, List

from acs_sdk.schemas.request.host import (
    FindHostsForMigrationRequest,
    ListDedicatedHostsRequest,
    ListHostHAProvidersRequest,
    ListHostHAResourcesRequest,
    ListHostTagsRequest,
    ListHostsRequest,
)

from .base import BaseService
from ..schemas.response.base import APIResponse


class Host(BaseService):
    """Service class for managing hosts in Apache CloudStack."""

    def list(self, payload: ListHostsRequest) -> APIResponse[List[Dict]]:
        """List hosts."""
        return self._execute(
            "listHosts",
            payload,
            envelope="listhostsresponse",
            entity="host",
        )

    async def list_async(self, payload: ListHostsRequest) -> APIResponse[List[Dict]]:
        """Asynchronously list hosts."""
        return await self._execute_async(
            "listHosts",
            payload,
            envelope="listhostsresponse",
            entity="host",
        )

    def find_for_migration(self, payload: FindHostsForMigrationRequest) -> APIResponse[List[Dict]]:
        """Find hosts suitable for migrating a virtual machine."""
        return self._execute(
            "findHostsForMigration",
            payload,
            envelope="findhostsformigrationresponse",
            entity="host",
        )

    async def find_for_migration_async(
        self, payload: FindHostsForMigrationRequest
    ) -> APIResponse[List[Dict]]:
        """Asynchronously find hosts suitable for migrating a virtual machine."""
        return await self._execute_async(
            "findHostsForMigration",
            payload,
            envelope="findhostsformigrationresponse",
            entity="host",
        )

    def list_dedicated(self, payload: ListDedicatedHostsRequest) -> APIResponse[List[Dict]]:
        """List dedicated hosts."""
        return self._execute(
            "listDedicatedHosts",
            payload,
            envelope="listdedicatedhostsresponse",
            entity="dedicatedhost",
        )

    async def list_dedicated_async(
        self, payload: ListDedicatedHostsRequest
    ) -> APIResponse[List[Dict]]:
        """Asynchronously list dedicated hosts."""
        return await self._execute_async(
            "listDedicatedHosts",
            payload,
            envelope="listdedicatedhostsresponse",
            entity="dedicatedhost",
        )

    def list_ha_providers(self, payload: ListHostHAProvidersRequest) -> APIResponse[List[Dict]]:
        """List host HA providers for a hypervisor type."""
        return self._execute(
            "listHostHAProviders",
            payload,
            envelope="listhosthaprovidersresponse",
            entity="haprovider",
        )

    async def list_ha_providers_async(
        self, payload: ListHostHAProvidersRequest
    ) -> APIResponse[List[Dict]]:
        """Asynchronously list host HA providers for a hypervisor type."""
        return await self._execute_async(
            "listHostHAProviders",
            payload,
            envelope="listhosthaprovidersresponse",
            entity="haprovider",
        )

    def list_ha_resources(self, payload: ListHostHAResourcesRequest) -> APIResponse[List[Dict]]:
        """List host HA resources."""
        return self._execute(
            "listHostHAResources",
            payload,
            envelope="listhostharesourcesresponse",
            entity="hostha",
        )

    async def list_ha_resources_async(
        self, payload: ListHostHAResourcesRequest
    ) -> APIResponse[List[Dict]]:
        """Asynchronously list host HA resources."""
        return await self._execute_async(
            "listHostHAResources",
            payload,
            envelope="listhostharesourcesresponse",
            entity="hostha",
        )

    def list_tags(self, payload: ListHostTagsRequest) -> APIResponse[List[Dict]]:
        """List host tags."""
        return self._execute(
            "listHostTags",
            payload,
            envelope="listhosttagsresponse",
            entity="hosttag",
        )

    async def list_tags_async(self, payload: ListHostTagsRequest) -> APIResponse[List[Dict]]:
        """Asynchronously list host tags."""
        return await self._execute_async(
            "listHostTags",
            payload,
            envelope="listhosttagsresponse",
            entity="hosttag",
        )

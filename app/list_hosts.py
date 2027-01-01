import click

from acs_sdk.schemas.request.host import (
    FindHostsForMigrationRequest,
    ListDedicatedHostsRequest,
    ListHostHAProvidersRequest,
    ListHostHAResourcesRequest,
    ListHostsRequest,
    ListHostTagsRequest,
)

from .dependencies import get_acs_client
from .table import print_table


def show(title, method, payload, fields) -> bool:
    """Call a host service method and print the given fields. Returns False on failure."""
    click.echo(click.style(f"\n📍 {title}:\n", fg="green", bold=True))
    try:
        items = method(payload).data or []
    except Exception as e:
        click.echo(click.style(f"Error: {e}", fg="red", bold=True))
        return False

    if not items:
        click.echo(click.style("None found.", fg="yellow"))
    else:
        print_table(
            [field.upper() for field in fields],
            [[item.get(field) for field in fields] for item in items],
        )
    return True


@click.command()
@click.option("--zone-id", help="Only list hosts in this zone")
@click.option("--host-id", help="Only list this host, its dedication and its HA config")
@click.option("--hypervisor", default="KVM", show_default=True, help="Hypervisor for HA providers")
@click.option("--vm-id", help="Also find hosts this VM can be migrated to")
def handle(zone_id, host_id, hypervisor, vm_id):
    """Exercise the (read-only) Host service actions.

    Examples:
      python -m app.list_hosts
      python -m app.list_hosts --zone-id <id> --vm-id <id>
    """
    host = get_acs_client().host

    results = [
        show(
            "Hosts",
            host.list,
            ListHostsRequest(type="Routing", zoneId=zone_id, id=host_id),
            ["name", "id", "state", "resourcestate", "hypervisor", "ipaddress", "clustername"],
        ),
        show(
            "Dedicated Hosts",
            host.list_dedicated,
            ListDedicatedHostsRequest(hostId=host_id),
            ["hostname", "hostid", "domainid", "accountid", "affinitygroupid"],
        ),
        show(
            f"Host HA Providers ({hypervisor})",
            host.list_ha_providers,
            ListHostHAProvidersRequest(hypervisor=hypervisor),
            ["haprovider"],
        ),
        show(
            "Host HA Resources",
            host.list_ha_resources,
            ListHostHAResourcesRequest(hostId=host_id),
            ["hostid", "haenable", "hastate", "haprovider"],
        ),
        show(
            "Host Tags",
            host.list_tags,
            ListHostTagsRequest(),
            ["name", "hostid", "isimplicit"],
        ),
    ]

    if vm_id:
        results.append(
            show(
                f"Hosts for migrating VM {vm_id}",
                host.find_for_migration,
                FindHostsForMigrationRequest(virtualMachineId=vm_id),
                ["name", "id", "suitableformigration", "requiresStorageMotion"],
            )
        )
    else:
        click.echo(click.style("\nSkipped findHostsForMigration (needs --vm-id).", fg="yellow"))

    if not all(results):
        raise SystemExit(1)


if __name__ == "__main__":
    handle()

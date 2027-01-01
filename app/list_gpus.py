import click

from acs_sdk.schemas.request.gpu import (
    DiscoverGpuDevicesRequest,
    ListGpuCardsRequest,
    ListGpuDevicesRequest,
    ListVgpuProfilesRequest,
)

from .dependencies import get_acs_client
from .table import print_table

DEVICE_FIELDS = [
    "id",
    "gpucardname",
    "vgpuprofilename",
    "gpudevicetype",
    "busaddress",
    "state",
    "managedstate",
    "hostname",
    "virtualmachinename",
]


def show(title, method, payload, fields) -> bool:
    """Call a GPU service method and print the given fields. Returns False on failure."""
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
@click.option("--host-id", help="Only list GPU devices on this host (root admin only)")
@click.option("--vm-id", help="Only list GPU devices allocated to this VM")
@click.option("--active-only", is_flag=True, help="Only list cards and profiles with a device")
@click.option(
    "--discover",
    is_flag=True,
    help="Make CloudStack refresh GPU devices from the host first (needs --host-id)",
)
def handle(host_id, vm_id, active_only, discover):
    """List GPU cards, GPU devices and vGPU profiles.

    Examples:
      python -m app.list_gpus
      python -m app.list_gpus --host-id <id> --discover
    """
    if discover and not host_id:
        raise click.UsageError("--discover needs --host-id")

    gpu = get_acs_client().gpu
    results = []

    if discover:
        results.append(
            show(
                f"Discovered GPU Devices on host {host_id}",
                gpu.discover_devices,
                DiscoverGpuDevicesRequest(id=host_id),
                DEVICE_FIELDS,
            )
        )

    results += [
        show(
            "GPU Cards",
            gpu.list_cards,
            ListGpuCardsRequest(activeOnly=active_only or None),
            ["id", "name", "deviceid", "devicename", "vendorid", "vendorname"],
        ),
        show(
            "GPU Devices",
            gpu.list_devices,
            ListGpuDevicesRequest(hostId=host_id, virtualMachineId=vm_id),
            DEVICE_FIELDS,
        ),
        show(
            "vGPU Profiles",
            gpu.list_vgpu_profiles,
            ListVgpuProfilesRequest(activeOnly=active_only or None),
            ["id", "name", "gpucardname", "videoram", "maxvgpuperphysicalgpu", "maxheads"],
        ),
    ]

    if not all(results):
        raise SystemExit(1)


if __name__ == "__main__":
    handle()

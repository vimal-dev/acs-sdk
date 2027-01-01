import click

from acs_sdk.schemas.request.capacity import ListCapacityRequest

from .dependencies import get_acs_client
from .table import print_table

CPU_TYPE = 1  # reported in MHz
BYTE_TYPES = {0, 2, 3, 6, 9}  # memory and the storage types are reported in bytes


def format_value(capacity_type, value) -> str:
    if value is None:
        return "-"
    if capacity_type in BYTE_TYPES:
        return f"{value / 1024**3:.2f} GiB"
    if capacity_type == CPU_TYPE:
        return f"{value} MHz"
    return str(value)


@click.command()
@click.option("--zone-id", help="Only list capacity for this zone")
@click.option("--pod-id", help="Only list capacity for this pod")
@click.option("--cluster-id", help="Only list capacity for this cluster")
@click.option("--type", "capacity_type", type=int, help="Capacity type, e.g. 0=memory, 1=CPU")
@click.option("--fetch-latest", is_flag=True, help="Make CloudStack recalculate capacities first")
def handle(zone_id, pod_id, cluster_id, capacity_type, fetch_latest):
    """List system capacity.

    Examples:
      python -m app.list_capacity
      python -m app.list_capacity --type 0 --zone-id <id>
    """
    payload = ListCapacityRequest(
        zoneId=zone_id,
        podId=pod_id,
        clusterId=cluster_id,
        type=capacity_type,
        fetchLatest=fetch_latest or None,
    )
    try:
        capacities = get_acs_client().capacity.list(payload).data or []
    except Exception as e:
        click.echo(click.style(f"Error: {e}", fg="red", bold=True))
        raise SystemExit(1)

    if not capacities:
        click.echo(click.style("No capacity records found.", fg="yellow"))
        return

    click.echo(click.style("\n📍 Capacity:\n", fg="green", bold=True))
    rows = []
    for item in capacities:
        kind = item.get("type")
        percent = item.get("percentused")
        rows.append(
            [
                item.get("zonename"),
                item.get("podname"),
                item.get("clustername"),
                kind,
                item.get("name"),
                format_value(kind, item.get("capacityused")),
                format_value(kind, item.get("capacitytotal")),
                None if percent is None else f"{percent}%",
            ]
        )
    print_table(
        ["ZONE", "POD", "CLUSTER", "TYPE", "NAME", "USED", "TOTAL", "USED %"],
        rows,
        right_align={"TYPE", "USED", "TOTAL", "USED %"},
    )


if __name__ == "__main__":
    handle()

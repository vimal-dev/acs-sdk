import click


def print_table(headers: list[str], rows: list[list], right_align: set[str] = frozenset()) -> None:
    """Print rows as an aligned text table. Missing values are shown as '-'."""
    cells = [["-" if value is None else str(value) for value in row] for row in rows]
    widths = [max(len(text) for text in column) for column in zip(headers, *cells)]

    def line(values: list[str]) -> str:
        return "  ".join(
            value.rjust(width) if header in right_align else value.ljust(width)
            for header, value, width in zip(headers, values, widths)
        ).rstrip()

    click.echo(click.style(line(headers), bold=True))
    click.echo("  ".join("-" * width for width in widths))
    for row in cells:
        click.echo(line(row))

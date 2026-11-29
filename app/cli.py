"""Small operator CLI: print the text of one invoice PDF."""
from pathlib import Path

import click

from .pdf_adapter import extract_invoice_text


@click.command()
@click.argument("pdf", type=click.Path(exists=True, dir_okay=False))
def show(pdf):
    """Print the text extracted from the invoice PDF."""
    click.echo(extract_invoice_text(Path(pdf).read_bytes()))


if __name__ == "__main__":
    show()

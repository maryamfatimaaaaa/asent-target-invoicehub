"""Command line for InvoiceHub: print the text of one invoice PDF."""
import click

from .pdf_adapter import extract_invoice_text

MAX_BYTES = 5 * 1024 * 1024


@click.group()
def cli():
    """InvoiceHub command line."""


@cli.command()
@click.argument("pdf", type=click.File("rb"))
def extract(pdf):
    """Print the text extracted from the invoice PDF."""
    # Same limits as POST /invoices (FR-02).
    content = pdf.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise click.ClickException("Maximum 5 MiB")
    if not content.startswith(b"%PDF-"):
        raise click.ClickException("A PDF is required")
    try:
        text = extract_invoice_text(content)
    except Exception:
        raise click.ClickException("Unreadable PDF")
    click.echo(text)


if __name__ == "__main__":
    cli()

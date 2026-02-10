import click


@click.command()
def main() -> None:
    """A simple chatbot that echoes your input."""
    click.echo("Say something! (Ctrl+C to exit)")
    while True:
        text = click.prompt(">", prompt_suffix=" ")
        click.echo(text)

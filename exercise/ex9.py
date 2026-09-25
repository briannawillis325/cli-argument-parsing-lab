import click
import os

@click.group ()
def cli ():
    pass

@cli.command ()
@click.argument ("directory")
def content (directory):
    files = os.listdir (directory)
    for file in files:
        click.echo (file)

@cli.command ()
@click.argument ("directory")
def count (directory):
    files = os.listdir (directory)
    click.echo (f"File Count: {len (files)}")

if __name__ == '__main__':
    cli ()
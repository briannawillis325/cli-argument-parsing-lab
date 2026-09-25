import click
import os

@click.command ()
@click.argument ("directory")
@click.option ("--list", "list_files", is_flag = True, help = "List files in the directory. ")

def main (directory, list_files):
    if list_files:
        files = os.listdir (directory)
        for file in files:
            click.echo (file)

if __name__ == '__main__':
    main ()
import click
import os

@click.command ()
@click.argument ("directory")
@click.argument ("extension")

def txt_files (directory, extension):
    try: 
        files = os.listdir (directory)
        for file in files:
            if file.endswith (extension):
                click.echo (file)
    except FileNotFoundError as e:
        print (f"Error: {e}")
        print ("Please try again later." )
        print ("Goodbye! ")

if __name__ == '__main__':
    txt_files ()
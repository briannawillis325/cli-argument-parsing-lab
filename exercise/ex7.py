import typer

app = typer.Typer ()

@app.command ()
def process (
    filename: str,
    output: str = typer.Option ('output.txt', '-o', '--output'),
    verbose: bool = typer.Option (False, '-v', '--verbose'), 
    help = "Print a summary of file processes. "):

    typer.echo ("---- File Process Summary ----")
    typer.echo (f"File Name: {filename}")
    typer.echo (f"Output File: {output}")
    typer.echo (f"Verbose: {verbose}")

if __name__ == '__main__':
    app ()
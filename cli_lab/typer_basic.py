import typer

app = typer.Typer ()

@app.command ()
def process (filename: str, verbose: bool = False):
    if verbose:
        typer.echo (f"Verbose mode: Processing {filename}...")
    else:
        typer.echo (f"Processing {filename}...")

if __name__ == '__main__':
    app ()
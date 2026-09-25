import typer

app = typer.Typer ()

@app.command ()
def process (filename: str, mode: str, count: int = typer.Argument (..., min = 1, max = 10)):
    if mode not in ['read', 'write']:
        typer.echo ("Error: mode must be in 'read' or 'write'. ")
        raise typer.Exit ()

    typer.echo (f"File Name: {filename}")
    typer.echo (f"Mode: {mode}")
    typer.echo (f"Count: {count}")

if __name__ == '__main__':
    app ()
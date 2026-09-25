import typer

app = typer.Typer ()

@app.command ()
def process (filename: str, count: int):

    if count < 0:
        typer.echo ("Count must be a positive integer. ")
        raise typer.Exit ()

    for c in range (count):
        typer.echo (f"Processing action {c + 1}/{count}")
    
if __name__ == '__main__':
    app ()

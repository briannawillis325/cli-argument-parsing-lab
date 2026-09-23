import typer 

app = typer.Typer ()

@app.command ()
def process (input_file: str, output: str = "output.txt", count: int = 1):
    typer.echo (f"Input: {input_file}\nOutput: {output}\nCount: {count}")

if __name__ == '__main__':
    app ()
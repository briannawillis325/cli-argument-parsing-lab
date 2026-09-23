import click

@click.command ()
@click.argument ("input_file")
@click.option ("--output", default = "output.txt", help = "Output file name. ")
@click.option ("--count", type = int, default = 1, help = "Number of iterations. ")

def process (input_file, output, count):
    click.echo (f"Input: {input_file}\nOutput: {output}\nCount: {count}")

if __name__ == '__main__':
    process ()
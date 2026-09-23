import click
# Click uses decorators for clean CLI syntax

@click.command ()
@click.argument ('filename')
@click.option ('--verbose', is_flag = True, help = 'Enable Verbose Mode. ')
# is_flag indicates whether or not a parameter will take an argument

def process (filename, verbose):
    if verbose:
        print (f"Verbose Mode: Processing {filename}...") 
    else:
        print (f"Processing {filename}...")

if __name__ == '__main__':
    process ()
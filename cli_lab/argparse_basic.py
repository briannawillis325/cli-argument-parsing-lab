import argparse
# module designed to parse arguments with automatic help generation

parser = argparse.ArgumentParser (description = "Process a file. ")
parser.add_argument ("filename", help = "Input file name. ")
parser.add_argument("--verbose", action = "store_true", help = "Enable verbose mode. ")

args = parser.parse_args ()
if args.verbose:
    print ("Verbose mode: Processing {args.filename}")
else:
    print (f"Processing {args.filename}")
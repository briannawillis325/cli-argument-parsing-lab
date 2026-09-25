import argparse 
import os

parser = argparse.ArgumentParser ()
parser.add_argument ("filename")
args = parser.parse_args ()

if not os.path.exists (args.filename):
    parser.error ("File does not exist. ")

print (f"Processing {args.filename}...")
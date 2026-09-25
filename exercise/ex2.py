import argparse

parser = argparse.ArgumentParser (description = "Process a file. ")
parser.add_argument ("filename", help = "Input file name. ")
parser.add_argument ("line_count", type = int, help = "Number of lines: 0-100")

args = parser.parse_args ()

if args.line_count < 1 or args.line_count > 100:
    print ("Invalid line count.")
    print ("This program only accepts files of length 0-100. ")
else: 
    print (f"File Name: {args.filename}")
    print (f"Line Count: {args.line_count}")
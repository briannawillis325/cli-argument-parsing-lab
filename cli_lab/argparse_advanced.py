import argparse

parser = argparse.ArgumentParser (description = "Process files with options. ")
parser.add_argument ("input_file", help = "Input file name. ")
parser.add_argument ("--output", help = "Output file name. ", default = "output.txt")
parser.add_argument ("--count", type = int, help = "Number of iterations. ", default = 1)

args = parser.parse_args ()
print (f"Input: {args.input_file}, Output: {args.output}, Count: {args.count}")
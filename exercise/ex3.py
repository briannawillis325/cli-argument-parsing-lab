import argparse

# define the parser & add a description
parser = argparse.ArgumentParser (description = "Process multiple files. ")

# add arguments to parser
parser.add_argument ("input_files", nargs = "+", help = "Provide multiple input files. ")
parser.add_argument ("-o", "--output", default = "output.txt", help = "Output file name. ")

# args contains all arguments passed from terminal
args = parser.parse_args ()

# displays input/output content
print (f"Input Files: {args.input_files}")
print (f"Output File: {args.output}")
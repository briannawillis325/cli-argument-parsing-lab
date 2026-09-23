import sys
# sys.argv - a list containing command-line arguments
# sys.argv [0] is the script name

print ("Script:", sys.argv [0])
print ("Arguments:", sys.argv [1:])

if len (sys.argv) != 2:
    print ("Usage: python basic_sys.py <filename>")
    sys.exit (1)
print (f"Processing File: {sys.argv [1]}")
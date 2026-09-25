import sys 

script = sys.argv [0]
arguments = sys.argv [1:]

print (f"Script: {script}")
print (f"Arguments: {arguments}")

try:
    print ("Displaying all .txt files passed as arguments...")

    i = 1
    for index in range (len (arguments)):
        if (sys.argv [i]).endswith ('.txt'):
            print (sys.argv [i])
        i += 1 

    print (f"{len (sys.argv)} total arguments passed. ")


except:
    print ("Error. Please check argument and try again. ")
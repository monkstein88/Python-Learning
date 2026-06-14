# Accessing files
# 
# The __builtins__ module can be examined using the dir() function to reveal that it
# contains a file object that defines several methods for working with files,
# including open(), read(), write(), and close().
# Before a file can be read or written, it firstly must always be opened using the
# open() method. This requires two string arguments to specify the name and
# location of the file, and one of the following “mode” specifiers in which to open
# the file:
#
#    File mode:                                         Operation:
#        r                          Open an existing file to read 
#        w                          Open an existing file to write. Creates a new file if none exists, 
#                                   or opens an existing file and discards all its previous contents
#        a                          Append text. Opens or creates a text file for writing at the end of the file
#        r+                         Open a text file to read from or write to
#        w+                         Open a text file to write to or read from
#        a+                         Open or creates a text file to read from or, a+ write to at the end of the file
# 
# Once a file is opened and you have a file object, you can get various details related to that file from its properties:
# 
#    Property:                                          Description:
#      name                         Name of the opened file
#      mode                         Mode in which the file was opened
#     closed                        Status Boolean value of True or False
#   readable( )                     Read permission Boolean value of True or False
#   writable( )                     Write permission Boolean value of True or False
#
# Note: File mode arguments are string values so must be surrounded by quotes.
#
# Note: You can also use a readlines() method that returns a list of all lines.

# Start a new Python script by creating a file object for a new text file 
# named “example.txt” to write content into
file = open('example.txt','w')

# Next, add statements to display the file name and mode
print('File Name:',file.name)
print('File Open Mode:',file.mode)

# Now, add statements to display the file access permissions
print('Readable:',file.readable())
print('Writable:',file.writable())

# Then, define a function to determine the file’s status
def get_status(f):
  if(f.closed != False):
    return 'Closed'
  else:
    return 'Open'
  
# Finally, add statements to display the current file status then close the file
# and display the file status once more
print('File Status:',get_status(file))
file.close()
print('\nFile Status:',get_status(file))

# Save the file in your scripts directory, then open a Command Prompt window there and run this program –
# to see a file get opened for writing then get closed

# > py .\access.py
# File Name: example.txt
# File Open Mode: w
# Readable: False
# Writable: True
# File Status: Open
#
# File Status: Closed

# Note: If your program tries to open a non-existent file in r mode, the interpreter will report an error.
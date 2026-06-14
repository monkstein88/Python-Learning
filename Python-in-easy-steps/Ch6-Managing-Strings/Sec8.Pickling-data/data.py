# Pickling data
# 
# In Python, string data can easily be stored in text files using the techniques
# demonstrated in the previous examples. Other data types, such as numbers, lists,
# or dictionaries, could also be stored in text files but would require conversion to
# strings first. Restoring that stored data to their original data type on retrieval
# would require another conversion. An easier way to achieve data persistence of
# any data object is provided by the “pickle” module.
# 
# The process of “pickling” objects stores a string representation of an object that
# can later be “unpickled” to its former state, and is a very common Python
# programming procedure.
# 
# An object can be converted for storage in a file by specifying the object and file
# as arguments to the pickle object’s dump() method. It can later be restored from
# that file by specifying the file name as the sole argument to the 'pickle' object’s
# load() method.
# 
# Unless the storage file needs to be human-readable for some reason, it is more
# efficient to use a machine-readable binary file.
#
# Where the program needs to check for the existence of a storage file, the “os”
# module provides a 'path' object with an isfile() method that returns True if a file
# specified within its parentheses is found.

# Start a new Python script by making “pickle” and “os” module methods available
import pickle, os

# Next, add a statement to test that a specific data file does not already exist
if not os.path.isfile('pickle.dat') : 
  # Now, add a statement to create a list of two elements if the specified file
  # is not found
  data = [0, 1]
  # Then, add statements to request user data to be assigned to each of the
  # list elements
  data[0] = input('Enter Topic:')
  data[1] = input('Enter Series:')
  # Next, add a statement to create a binary file for writing to
  file = open('pickle.dat','wb')
  # Now, add a statement to dump the values contained in the variables as
  # data into the binary file
  pickle.dump(data,file)
  # Then, after writing the file remember to close it
  file.close()
# Next, add alternative statements to open an existing file to read from if a
# specific data file does already exist
else:
  file = open('pickle.dat','rb')
  # Now, add statements to load the data stored in that existing file into a
  # variable then close the file
  data = pickle.load(file)
  file.close()
  # Finally, add a statement to display the restored data
  print('\nWelcome Back To:', data[0], data[1])

# Save the file in your scripts directory, then open a Command prompt
# window there and run this program – to see user input get stored in a file
# then get retrieved

# Note: Pickling is the standard way to create Python objects that can be used in other
# programs.

# Note: Although this example just stores two string values in a list, pickling can store
# almost any type of Python object.
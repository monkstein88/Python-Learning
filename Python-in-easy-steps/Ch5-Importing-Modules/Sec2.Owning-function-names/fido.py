# Start another Python script by making all “dog” module functions available
from dog import *

# Then, request the user enters a name to overwrite the default argument value
pet = input('Enter A Pet Name: ')

# Finally, call each function, passing the user-defined value as the argument
bark(pet)
lick(pet)
nap(pet)

# Save the file in your scripts directory, then open a Command Prompt window there and run these programs – 
# to see output from the imported functions

# Note: For larger programs you can import modules into other modules to build a module hierarchy.
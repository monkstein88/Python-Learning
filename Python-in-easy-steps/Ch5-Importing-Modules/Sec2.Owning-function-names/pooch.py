# Start a new Python script with a statement to make individual “dog” module functions available
from dog import bark, lick, nap

# Note: Where you import individual function names, the module name does not get imported – so it cannot be used
# as a prefix.

# Next, call each function without supplying an argument
bark()
lick()
nap()

# Now, call each function again and pass an argument value to each then save the file
nap('Pooch')
lick('Pooch')
nap('Pooch')
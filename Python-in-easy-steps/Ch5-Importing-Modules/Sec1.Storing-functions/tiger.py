# Start another Python script by making the “cat” module functions available once more
import cat 

# Then, request the user enters a name to overwrite the default argument value
pet = input('Enter A Pet Name: ')

# Finally, call each function, passing the user-defined value as the argument
cat.purr(pet)
cat.lick(pet)
cat.nap(pet)

# Save the file in your scripts directory, then open a Command Prompt
# window there and run these programs – to see output from the imported
# module

# Note: You can create an alias when importing a module using 'import as' keywords. 
# For example, 'import cat as tom' allows you to use 'tom' as the function prefix in calls.



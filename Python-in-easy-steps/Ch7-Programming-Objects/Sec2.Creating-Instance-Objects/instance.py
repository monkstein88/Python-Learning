# Start another Python script by making features of the class file available,
# then display its document string
from Bird import *
print('\nClass Instances Of:\n',Bird.__doc__)

# Next, add a statement to create an instance of the class and pass a string
# argument value to its instance variable
polly = Bird('Squawk, squawk!')

# Now, display this instance variable value and call the class method to
# display the common class variable value
print('\nNumber of Birds:', polly.count)
print('Polly Says:',polly.talk())

# Create a second instance of the class, passing a different string argument
# value to its instance variable
harry = Bird('Tweet, tweet!')

# Finally, display this instance variable value and call the class method to
# display the common class variable value
print('\nNumber of Birds',harry.count)
print('Harry Says:',harry.talk())

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to see two instances of the Bird
# class get created

# > py .\instance.py
#
# Class Instances Of:
#  A base class to define bird properties
#
# Number of Birds: 1
# Polly Says: Squawk, squawk!
#
# Number of Birds 2
# Harry Says: Tweet, tweet!

# Note: The class variable count can also be referenced with Bird.count, but the
# encapsulated instance variable 'sound' can only be accessed by calling an
# instance’s talk() method.
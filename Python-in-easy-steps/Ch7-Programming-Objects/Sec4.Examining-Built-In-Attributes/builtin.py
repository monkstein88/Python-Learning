# Examining built-in attributes
# 
# Each Python class is automatically created with a number of built-in private
# attributes whose values can be referenced using dot notation. For example, with
# class-name.__ doc__ to see the document string attribute value of a specified class
# name.
# 
# The built-in dir() function can be used to display a list of all the built-in attributes
# in a class specified within its parentheses by testing whether each attribute name
# begins with an underscore.
# 
# The built-in __dict__ attribute contains a “namespace” dictionary of class
# component keys and their associated values. The dictionary of a base class
# includes its default __init__() method, and all class methods and attributes. The
# dictionary of a class instance includes its instance attributes.

# Start a new Python script by making features of the Bird class available
# that was created before
from Bird import *

# Next, add a statement to create an instance of the class
zola = Bird('Beep, beep!')

# Now, add a loop to display all built-in instance attributes
print('\nBuilt-in Instance Attributes...')
for attrib in dir(zola):
  if(attrib[0]=='_'):
    print(attrib)
    #print(attrib,':',getattr(zola,attrib))

# Then, add a loop to display all items in the class dictionary
print('\nClass Dictionary...')
for item in Bird.__dict__:
  print(item,':',Bird.__dict__[item])

# Finally, add a loop to display all items in the instance dictionary
print('\nInstance Dicitonary...')
for item in zola.__dict__:
  print(item,':',zola.__dict__[item])

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to examine the built-in attributes

#  py .\builtin.py
#
# Built-in Instance Attributes...
# __class__
# __delattr__
# __dict__
# __dir__
# __doc__
# __eq__
# __format__
# __ge__
# __getattribute__
# __getstate__
# __gt__
# __hash__
# __init__
# __init_subclass__
# __le__
# __lt__
# __module__
# __ne__
# __new__
# __reduce__
# __reduce_ex__
# __repr__
# __setattr__
# __sizeof__
# __str__
# __subclasshook__
# __weakref__
#
# Class Dictionary...
# __module__ : Bird
# __doc__ : A base class to define bird properties
# count : 1
# __init__ : <function Bird.__init__ at 0x0000023A36611BC0>
# talk : <function Bird.talk at 0x0000023A36611C60>
# __dict__ : <attribute '__dict__' of 'Bird' objects>
# __weakref__ : <attribute '__weakref__' of 'Bird' objects>
#
# Instance Dicitonary...
# sound : Beep, beep!


# The class dictionary output displays all class attributes, whereas the instance
# dictionary output displays only instance attributes – the class attributes are
# shared by the instance.

# Note: A class instance is first created in this program so the __init__() method has
#       been called to increment the count value before the dictionary gets listed.

# Note: The __weakref__ attribute is simply used internally for automatic garbage
#       collection of “weak references” in the program for efficiency.
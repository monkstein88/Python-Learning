# Harnessing polymorphism
# 
# The three cornerstones of Object Oriented Programming (OOP) are
# encapsulation, inheritance, and polymorphism. Examples earlier in this chapter
# have demonstrated how data can be encapsulated within a Python class, and how
# derived classes inherit the properties of their base class. This example introduces
# the final cornerstone principle of polymorphism.
# 
# The term “polymorphism” (from Greek, meaning “many forms” ) describes the
# ability to assign a different meaning, or purpose, to an entity according to its
# context.
# 
# In Python, the + character entity can be described as polymorphic because it
# represents either the arithmetical addition operator, in the context of numerical
# operands, or the string concatenation operator, in the context of character
# operands.
#
# Perhaps more importantly, Python class methods can also be polymorphic
# because the Python language uses “duck typing” – meaning... if it walks like a
# duck, swims like a duck, and quacks like a duck, then that bird is reckoned to be
# a duck.
# 
# In a duck-typed language you can create a function to take an object of any type
# and call that object’s methods. If the object does indeed have the called methods
# (is reckoned to be a duck) they are executed, otherwise the function signals a
# run-time error.
# 
# Like-named methods of multiple classes can be created, and instances of those
# classes will execute the associated version.

# Save the two class files, then start a new Python script by making
# features of both classes available
from Duck import *
from Mouse import *

# Next, define a function that accepts any single object as its argument and
# attempts to call methods of that object
def describe(object):
  object.talk()
  object.coat()

# Now, create an instance object of each class
donald = Duck()
mickey = Mouse()

# Finally, add statements to call the function and pass each instance object
# to it as an argument
describe(donald)
describe(mickey)

# Save the file in your scripts directory and open a Command Prompt
# window there, then run this program – to see the methods of associated
# versions get called.
# 
# Object Oriented Programming with Python allows
# data encapsulation, inheritance, and polymorphism. Base class methods
# can be overridden by like-named methods in derived classes. Python
# does not, however, support the technique of “overloading” found in other
# languages – in which methods of the same name can be created with
# different argument lists in a single class.

# > py .\polymorph.py
#
# Duck Says: Quack!
# Duck Wears: Feathers
#
# Mouse Says: Squeak!
# Mouse Wears: Fur

# Note: A class can have only one method with a given name – method overloading is
# not supported in Python.
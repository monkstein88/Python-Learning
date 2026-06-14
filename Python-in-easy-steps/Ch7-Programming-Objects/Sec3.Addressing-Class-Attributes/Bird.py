# Creating instance objects
# 
# An “instance” of a class object is simply a copy of the prototype created by
# calling that class name’s constructor and specifying the required number of
# arguments within its parentheses. The call’s arguments must match those
# specified by the __init__() method definition – other than a value for the internal
# self argument.
# 
# The class instance object returned by the constructor is assigned to a variable
# using the syntax instance-name = ClassName( args ).
# Dot notation can be used to reference the methods and class variable attributes of
# an instance object by suffixing their name as instance-name.method-name() or instance-
# name.attribute-name.
# 
# Typically, a base class can be defined as a Python module file so it can be
# imported into other scripts where instance objects can be easily created from the
# “master” class prototype.

# Start a new Python script by declaring a new class with a descriptive
# document string
class Bird:
  '''A base class to define bird properties'''
  # Next, add an indented statement to declare and initialize a class variable 
  # attribute with an integer zero value
  count = 0
  # Now, define the initializer class method to initialize an instance variable  
  # and to increment the class variable
  def __init__(self, chat):
    self.sound = chat
    Bird.count += 1
  # Finally, add a class method to return the value of the instance variable
  # when called – then save this class file
  def talk(self):
    return self.sound
  
# Note: A constructor creates an instance of a class and is simply the class name
#       followed by parentheses containing any required argument values.

# Note: You must not pass an argument value for the self argument, as this is
#       automatically incorporated by Python.

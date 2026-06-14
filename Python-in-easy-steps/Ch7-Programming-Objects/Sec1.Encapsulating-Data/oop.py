# Encapsulating data
# 
# A “class” is a specified prototype describing a set of properties that characterize
# an object. Each class has a data structure that can contain both functions and
# variables to characterize the object.
# 
# The properties of a class are referred to as its data “members”. Class function
# members are known as its “methods”, and class variable members (declared
# within a class structure but outside any method definitions) are known as its
# “attributes”.
#
# Class members can be referenced throughout a program using dot notation,
# suffixing the member name after the class name, with syntax of class-name.method-
# name() or class-name.attribute-name.
#
# A class declaration begins with the class keyword, followed by a programmer-
# specified name (adhering to the usual Python naming conventions but beginning
# in uppercase) then a : colon. Next, come indented statements optionally
# specifying a class document string, class variable attribute declarations, and class
# method definitions – so the class block syntax looks like this:
#
#  class ClassName :
#    ‘‘‘ class-documentation-string ’’’
#        class-variable-declarations
#        class-method-definitions
#
# The class declaration, which specifies its attributes and methods, is a blueprint
# from which working copies (“instances”) can be made.
#
# All variables declared within method definitions are known as “instance”
# variables and are only available locally within the method in which they are
# declared – they cannot be directly referenced outside the class structure.
# Typically, instance variables contain data passed by the caller when an instance
# copy of the class is created. As this data is only available locally for internal use,
# it is effectively hidden from the rest of the program. This technique of data
# “encapsulation” ensures that data is securely stored within the class structure and
# is the first principle of Object Oriented Programming (OOP).
# 
# Note: It is conventional to begin class names with an uppercase character, and object
# names with lowercase.
# 
# All properties of a class are referenced internally by the dot notation prefix 'self' –
# so an attribute named “sound” is self.sound. Additionally, all method definitions in
# a class must have self as their first argument – so a method named “talk” is talk(self).
# When a class instance is created, a special __init__( self ) method is automatically
# called. Subsequent arguments can be added in its parentheses if values are to be
# passed to initialize its attributes.
# 
# A complete Python class declaration could look like this example:
#
# class Critter: 
#   '''A base class for all critter properties.'''
#   
#   count = 0
#   
#   def __init__(self, chat):
#     self.sound = chat 
#     Critter.count
#
#   def talk(self): 
#     return self.sound
#
# It is useful to examine the class components of this example:
#
#  • The variable 'count' is a class variable whose integer value gets shared among
#    all instances of this class – this value can be referenced as Critter.count from
#    inside or outside the class.
#  
#  • The first method __init__() is the initialization method that is automatically
#    called when an instance of the class is created.
#
#  • The __init__() method in this case initializes an instance variable sound, with a
#    value passed from the chat argument, and increments the value of the count
#    class variable whenever an instance of this class is created.
#
#  • The second method talk() is declared like a regular function, except the first
#    argument is self, which is automatically incorporated – no value needs to be
#    passed from the caller.
#
#  • The talk() method in this case simply returns the value encapsulated in the
#    sound instance variable.
#
# Note: The class documentation string can be accessed via the special__doc__ docstring
#       attribute with Classname.__doc__.
#
# Note: While a program class cannot perfectly emulate a real-word object, the aim is to
#       encapsulate all relevant attributes and actions.
#
#
#
#
#
#
#
#
#
#
#
#
#
#
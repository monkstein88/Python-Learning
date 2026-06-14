# Overriding base methods
# 
# A method can be declared in a derived class to override a matching method in
# the base class – if both method declarations have the same name and the same
# number of listed arguments. This effectively hides the base class method as it
# becomes inaccessible unless it is called explicitly, using the base class name for
# identification.
# 
# Where a method in a base class supplies a default argument value this can be
# used in an explicit call to the base method, or alternative values can be supplied
# by overriding methods.

# Save the three class files, then start a new Python script by making
# features of both derived classes available
from Man import *
from Hombre import *

# Next, create an instance of each derived class, initializing the “name”
# instance variable attribute
guy_1 = Man('Richard')
guy_2 = Hombre('Ricardo')

# Now, call the overriding methods of each derived class, assigning
# different values to the “msg” argument
guy_1.speak('It\'s a beautiful evening.\n')
guy_2.speak('Es una tarde hermosa.\n')

# Finally, explicitly call the base class method, passing a reference to each
# derived class – but none for the “msg” variable so its default value will
# be used
Person.speak(guy_1)
Person.speak(guy_2)

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to see output from overriding and
# base class methods

# > py .\override.py
# Richard :     
#         Hello! It's a beautiful evening.
#
# Ricardo :
#         Hola! Es una tarde hermosa.
#
# Richard (Calling The Base Class)
# Ricardo (Calling The Base Class)

# Note: The method declaration in the derived class must exactly match that in the base
#       class to override it.


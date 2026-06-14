# Inheriting features
# 
# A Python class can be created as a brand new class, like those in previous
# examples, or can be “derived” from an existing class. Importantly, a derived
# class inherits members of the parent (base) class from which it is derived – in
# addition to its own members.
#
# The ability to inherit members from a base class allows derived classes to be
# created that share certain common properties, which have been defined in the
# base class. For example, a “Polygon” base class may define width and height
# properties that are common to all polygons. Classes of “Rectangle” and
# Triangle” could be derived from the Polygon class – inheriting width and height
# properties, in addition to their own members defining their unique features.
# 
# The virtue of inheritance is extremely powerful, and is the second principle of
# Object Oriented Programming (OOP).
#
# A derived class declaration adds ( ) parentheses after its class name specifying
# the name of its parent base class.


# Save the three class files then start a new Python script by making
# features of both derived classes available
from Rectangle import *
from Triangle import *

# Next, create an instance of each derived class
rect = Rectangle()
trey = Triangle()

# Now, call the class method inherited from the base class, passing
# arguments to assign to the class variables
rect.set_values(4,5)
trey.set_values(4,5)

# Finally, display the result of manipulating the class variables inherited
# from the base class
print('Rectangle area:',rect.area())
print('Triangle area:',trey.area())


# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to see output get displayed using
# inherited features

# > py .\inherit.py
# Rectangle area: 20
# Triangle area: 10.0

# Note: A class declaration can derive from more than one class by listing multiple base
#       classes in the parentheses after its name in the declaration.

# Note: Don’t confuse class instances and derived classes – an instance is a copy of a
#       class, whereas a derived class is a new class that inherits properties of the base
#       class from which it is derived.
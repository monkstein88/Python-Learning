# Manipulating strings
#
# String values can be manipulated in a Python program using the various operators listed in the table below:
#
# Operator:                         Description:                                                                       Example:
#   +                   Concatenate – join strings together                                                         ‘Hello’ + ‘Mike’
#   *                   Repeat – multiply the string                                                                ‘Hello’ * 2
#   [ ]                 Slice – select a character at a specified index position                                    ‘Hello’[0]
#   [ : ]               Range Slice – select characters in a specified index range                                  ‘Hello’ [ 0 : 4 ]
#   in                  Membership Inclusive – return True if characterexists in the string                         ‘H’ in ‘Hello’
#   not in              Membership Exclusive – return True if character doesn’t exist in string                     ‘h’ not in ‘Hello’
#   r/R                 Raw String – suppress meaning of escape characters                                          print( r’\n’ )
#   ‘‘‘ ‘‘‘             Docstring – describe a module, function, class, or method                                   def sum( a,b ) :‘‘‘ Add Args ‘‘‘
#
# The [ ] slice operator and [ : ] range slice operator recognize that a string is simply
# a list containing an individual character within each list element, which can be
# referenced by their index number. 
# 
# Note: The membership operators perform a case-sensitive match, so ‘A’ in ‘abc’ will fail.
#
# Similarly, the in and not in membership operators iterate through each element seeking to match the specified character.
#
# The raw string operator r(or uppercase R) must be placed immediately before the
# opening quote mark to suppress escape characters in the string, and is useful
# when the string contains the backslash character.
# 
# A “docstring” is a descriptive string literal that occurs as the first statement in a
# module, a function, a class, or a method definition. This should be enclosed
# within triple single quote marks. Uniquely, the docstring becomes the __doc__
# special attribute of that object, so can be referenced using its name and dot-
# suffixing. All modules should normally have docstrings, and all functions and
# classes exported by a module should also have docstrings.
# 
# Note: The Range Slice returns the string up to, but not including, the final specified
# index position.

# Start a new Python script by defining a simple function that includes a docstring description
def display(s):
  '''Display an argument value.'''
  print(s)

# Next, add a statement to display the function description
display(display.__doc__)

# Now, add a statement to display a raw string value that contains the backslash character
display(r'C:\Program Files')

# Then, add a statement to display a concatenation of two string values that include an escape character and a space
display('\nHello'+'Python')

# Next, add a statement to display a slice of a specified string within a range of element index numbers
display('Python In Easy Steps\n'[7:])

# Finally, display the results of seeking characters within a specified string
display('P' in "Python")
display('p' in "Python")

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see manipulated strings get displayed

# Note: The doc keyword is preceded by TWO _underscore characters and followed by TWO _underscore characters.

# Note: Remember that strings must be enclosed within either single quote marks or double quote marks.

# Note: With range slice, if the start index number is omitted, zero is assumed, and if the end index number is omitted, the string length is assumed.


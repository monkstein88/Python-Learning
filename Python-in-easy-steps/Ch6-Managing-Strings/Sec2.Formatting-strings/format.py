# Formatting strings
# 
# The Python built-in dir() function can be useful to examine the names of
# functions and variables defined in a module by specifying the module name
# within its parentheses. Interactive mode can easily be used for this purpose by
# importing the module name then calling the dir() function. The example below
# examines the “dog” module created here (Ch.5-Importing Modules; Sec.2-Owning-function-names) 
# in the previous chapter:
#
#
#    PS C:\Users\MonkPC\workspaces\GENERAL\Python\Python-in-easy-steps\Ch5-Importing-Modules\Sec2.Owning-function-names> ls
#   
#   
#        Directory: C:\Users\MonkPC\workspaces\GENERAL\Python\Python-in-easy-steps\Ch5-Importing-Modules\Sec2.Owning-function-names
#   
#   
#    Mode                 LastWriteTime         Length Name
#    ----                 -------------         ------ ----
#    d-----          8/7/2024   9:54 PM                __pycache__
#    -a----          8/7/2024   9:53 PM           1844 dog.py
#    -a----          8/7/2024  10:02 PM            590 fido.py
#    -a----          8/7/2024   9:53 PM            482 pooch.py
#   
#   
#    PS C:\Users\MonkPC\workspaces\GENERAL\Python\Python-in-easy-steps\Ch5-Importing-Modules\Sec2.Owning-function-names> python 
#    Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
#    Type "help", "copyright", "credits" or "license" for more information.
#    >>> import dog
#    >>> for i in dir(dog):
#    ...   print(i) 
#    ... 
#    __builtins__
#    __cached__  
#    __doc__     
#    __file__    
#    __loader__  
#    __name__    
#    __package__ 
#    __spec__
#    bark
#    lick
#    nap
#    >>>
#
#
# Those defined names that begin and end with a double underscore are Python
# objects, whereas the others are programmer-defined. The '__builtins__' module can
# also be examined using the dir() function, to examine the names of functions and
# variables defined by default, such as the print() function and a str object.
#
# The 'str' object defines several useful methods for string formatting, including an
# actual format() method that performs replacements. A string to be formatted by the
# format() method can contain both text and “replacement fields” marking places
# where text is to be inserted from an ordered comma-separated list of values.
# Each replacement field is denoted by { } braces, which may, optionally, contain
# the index number position of the replacement in the list.
#
# Strings may also be formatted using the C-style %s substitution operator to mark
# places in a string where text is to be inserted from a comma-separated ordered
# list of values.
# 
# Note: Notice that the __doc__ attribute introduced in the previous example appears listed
# here by the dir() function.
#
# Note: Do not confuse the str object described here with the str() function that converts
# values to the string data type.


# Start a new Python script by initializing a variable with a formatted string
snack = '{} and {}'.format('Burger','Fries') 

# Next, display the variable value to see the text replaced in their listed order
print('\nReplaced:', snack)

# Now, assign a differently-formatted string to the variable
snack = '{1} and {0}'.format('Burger','Fries')

# Then, display the variable value again to see the text now replaced by their specified index element value
print('Replace:',snack)

# Assign another formatted string to the variable
snack = '%s and %s'%('Milk','Cookies')

# Finally, display the variable value once more to see the text substituted in their listed order
print('\nSubstituted:',snack)

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to see formatted strings get
# displayed:

# py .\format.py
#
# Replaced: Burger and Fries
# Replace: Fries and Burger
#
# Substituted: Milk and Cookies

# Note: You cannot leave spaces around the index number in the replacement field.

# Note: Other data types can be substituted using %d for a decimal integer, %c for a
# character, and %f for a floating-point number.

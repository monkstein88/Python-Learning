# Handling exceptions
#
# Sections of a Python script in which it is possible to anticipate errors, such as
# those handling user input, can be enclosed in a 'try except' block to handle
# “exception errors”. The statements to be executed are grouped in a 'try :' block,
# and exceptions are passed to the ensuing 'except :' block for handling. Optionally,
# this may be followed by a 'finally :' block containing statements to be executed
# after exceptions have been handled.
#
# Python recognizes many built-in exceptions such as the NameError, which occurs
# when a variable name is not found, the IndexError, which occurs when trying to
# address a non-existent list index, and the ValueError, which occurs when a built-in
# operation or function receives an argument that has an inappropriate value.
# Each exception returns a descriptive message that can, usefully, be assigned to a
# variable with the 'as' keyword. This can then be used to display the nature of the
# exception when it occurs.
#
#
# # Start a new Python script by initializing a variable with a string value
# title = "Python In Easy Steps"
#
# # Next, add a try statement block that attempts to display the variable value – but specifies the name incorrectly
# try :
#   print(titel)
# # Now, add an except statement block to display an error message when a NameError occurs
# except NameError as msg:
#   print(msg)
#
# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see how the error gets handled
#
# Note: Discover more built-in exceptions online at http://docs.python.org/3/library/exceptions.html
#
#
# Multiple exceptions can be handled by specifying their type as a comma-separated list in parentheses within the except block:
#
# except ( NameError , IndexError ) as msg :
#   print( msg )


# You can also compel the interpreter to report an exception by using the 'raise' 
# keyword to specify the type of exception to be recognized and a custom
# descriptive message in parentheses.

# Start a new Python script by initializing a variable with an integer value
day = 32

# Next, add a try statement block that tests the variable value then specifies an exception and custom message
try :
  if day > 31 :
    raise ValueError('Invalid Day Number')
  # More statements to execute get added here. 

# Now, add an except statement block to display an error message when a ValueError occurs
except ValueError as msg:
  print('The Program found An',msg)

# Then, add a finally statement block to display a message after the exception has been handled successfully
finally: 
  print('But Today Is Beautiful Anyway.')

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see the raised error get handled  

# Note: Statements in the try block are all executed unless or until an exception occurs.
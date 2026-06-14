# Returning values
#
# Like Python’s built-in str() function, which returns a string representation of the
# value specified as its argument by the caller, custom functions can also return a
# value to their caller by using the Python 'return' keyword to specify a value to be
# returned. For example, to return to the caller the total of adding two specified
# argument values, like this:
#
# def sum( a , b ) :
#   return a + b
#
# The returned result may be assigned to a variable by the caller for subsequent
# use by the program, like this:
#
# total = sum( 8 , 4 )
# print( ‘Eight Plus Four Is:’ , total )
#
# Or the returned result may be used directly “in-line”, like this:
#
# print( ‘Eight Plus Four Is:’ , sum( 8 , 4 ) )
#
# Typically, a return statement will appear at the very end of a function block to
# return the final result of executing all statements contained in that function.
# A return statement may, however, appear earlier in the function block to halt
# execution of all subsequent statements in that block. This immediately resumes
# execution of the program at the caller. Optionally, the 'return' statement may
# specify a value to be returned to the caller or the value may be omitted. Where
# no value is specified, a default value of 'None' is assumed. Typically, this is used to
# halt execution of the function statements after a conditional test is found to be
# False. For example, where a passed argument value is below a specified number:
#
# def sum( a , b ) :
#   if a < 5 :
#     return
#   return a+b
#
# In this case, the function will return the default value 'None' when the first passed
# argument value is below five and the final statement will not be executed.
#
# Where the function is to perform arithmetic, user input can be validated for
# integer values with the built-in isdigit() function.
#
# Note: You can specify a default value for an argument in the function definition.

# Start a new Python script by initializing a variable with user input of an integer value for manipulation 
num = input('Enter an integer: ')

# Next, add a function definition that accepts a single argument value to be passed from the caller
def square(num):
  # Now, insert into the function block an indented statement to validate the passed value as an integer 
  # or halt further execution of the function’s statements
  if not num.isdigit():
    return 'Invalid Entry'
  # Then, add indented statements to cast the passed value as an int data type then return the sum of 
  # squaring that value to the caller
  num = int(num)
  return num * num

# Finally, add a statement to output a string and the returned value from the function call
print(num,'Square is:',square(num))

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see the function display the returned values

# Note: Remember that user input is read as a 'str' data type – so must be cast into an 'int' or 'float' data type for arithmetic.
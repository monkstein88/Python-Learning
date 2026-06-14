# Understanding scope
#
# Previous examples in this book have used built-in functions of the Python
# programming language, such as the print() function. However, most Python
# programs contain a number of custom functions that can be called as required
# when the program runs.
#
# A custom function is created using the def (definition) keyword followed by a
# name of your choice and ( ) parentheses. The programmer can choose any name
# for a function except the Python keywords listed on the inside front cover of this
# book, and the name of an existing built-in function. This line must end with a :
# colon character, then the statements to be executed whenever the function gets
# called must appear on lines below and be indented. Syntax of a function
# definition, therefore, looks like this:
#
#  def function-name ( ) :
#    statements-to-be-executed
#    statements-to-be-executed
#
# Once the function statements have been executed, program flow resumes at the
# point directly following the function call. This modularity is very useful in
# Python programming to isolate set routines so they can be called upon
# repeatedly.
#
# To create custom functions it is necessary to understand the accessibility
# (“scope”) of variables in a program:
#
# • Variables created outside functions can be referenced by statements inside
#   functions – they have “global” scope.
#
# • Variables created inside functions cannot be referenced from outside the
#   function in which they have been created – these have “local” scope.
#
# The limited accessibility of local variables means that variables of the same
# name can appear in different functions without conflict.
# If you want to coerce a local variable to make it accessible elsewhere, it must
# first be declared with the Python 'global' keyword followed by its name only. It
# may subsequently be assigned a value that can be referenced from anywhere in
# the program. Where a global variable and a local variable have the same name,
# the function will use the local version.
#
# Note: Function statements must be indented from the definition line by the same
# amount so the Python interpreter can recognize the block.
#
# Note: Avoid using global variables in order to prevent accidental conflict – use only
# local variables where possible.

# Start a new Python script by initializing a global variable
global_var = 1 

# Next, create a function named “my_vars” to display the value contained within the global variable
def my_vars():
  print('Global variable:', global_var)
  # Now, add indented statements to the function block to initialize a local variable and display the value it contains
  local_var = 2 
  print('Local variable:',local_var)
  # Then, add indented statements to the function block to create a coerced global variable and assign an initial value
  global inner_var
  inner_var = 3

# Add a statement after the function to call upon that function to execute the statements it contains 
my_vars()

# Finally, add a statement to display the value contained in the coerced global variable
print('Coerced Global:',inner_var)

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see the custom function display the variable values

# Note: Variables that are not global but appear in some outer scope can be addressed using the 'nonlocal' keyword.
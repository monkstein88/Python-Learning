# Debugging assertions
# 
# When tracking down (debugging) errors in your code it is often useful to
# “comment-out” one or more lines of code by prefixing each line with the # hash
# character – as used for your comments. The Python interpreter will then omit
# execution of those lines so helps to localize where a problem lies. For example,
# where you suspect a variable assignment problem it can be excluded, like this:
#
# elem = elem / 2
#
# If the program now runs without errors, the commented-out assignment can be
# assumed to be problematic.
#
# Another useful debugging technique employs the Python 'assert' keyword to add
# error-checking code to your script. This examines a specified test expression for
# a Boolean True or False result, and reports an “AssertionError” when the test fails.
# Optionally, an 'assert' statement can include a descriptive message to supply when
# reporting an AssertionError, and has this syntax:
#
# assert test-expression , descriptive-message
#
# When the test expression fails, the interpreter reports the AssertionError and
# halts execution of the script, but when the test succeeds, the assert statement does
# nothing, and execution of the script continues.
# Employing assert statements is an effective way to document your script, as their
# descriptive messages provide commentary and their tests alert you when your
# code is erroneous.
#
# Assert versus Exception
# At first glance, an AssertionError can appear confusingly similar to an
# Exception, but it is important to recognize their distinctions:
#
# • Exceptions provide a way to handle errors that may legitimately occur at
#   runtime.
#
# • AssertionErrors provide a way to alert the programmer to mistakes during
#   development.
#
# Typically, 'assert' statements will be removed from release versions of a program
# after debugging is complete, whereas 'except' statements will remain to handle
# runtime errors.
#
# Note: You can have the interpreter ignore all assert statements using a -O switch in the 
# run command – for example,python -O assert.py

# Start a new Python script by initializing a list with several string values
chars = ["Alpha","Beta","Gamma","Delta","Epsilon"]

# Next, define a function to accept a single argument
def display(elem): 
  # Now, add indented statements in the function body to ensure the passed argument value is
  # an integer, then display a list element of that index number
  assert type(elem) is int, "Argument Must Be Integer!"
  print('List Element',elem,'=',chars[elem])

# Then, initialize a variable with an integer value and call the function, passing this variable value as its argument
elem = 4
display(elem)

# Finally, change the variable value, then call the function once more, passing the new variable value as its argument
elem = elem / 2
display(elem)

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see an AssertionError reported

# Note: This 'AssertionError' occurs because the division operation returns a float value, not an integer value.

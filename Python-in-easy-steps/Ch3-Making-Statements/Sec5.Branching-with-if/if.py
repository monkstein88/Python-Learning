# Branching with if
#
# The Python if keyword performs the basic conditional test that evaluates a given
# expression for a Boolean value of True or False. This allows a program to proceed
# in different directions according to the result of the test, and is known as
# “conditional branching”.
#
# The tested expression must be followed by a : colon, then statements to be
# executed when the test succeeds should follow below on separate lines, and each
# line must be indented from the if test line. The size of the indentation is not
# important, but it must be the same for each line. So the syntax looks like this:
#
#  if test-expression :
#     statements-to-execute-when-test-expression-is-True
#     statements-to-execute-when-test-expression-is-True
#
# Optionally, an if test can offer alternative statements to execute when the test
# fails by appending an else keyword after the statements to be executed when the
# test succeeds. The else keyword must be followed by a : colon and aligned with
# the if keyword, but its statements must be indented in a likewise manner, so its
# syntax looks like this:
#
# if test-expression :
#   statements-to-execute-when-test-expression-is-True
#   statements-to-execute-when-test-expression-is-True
# else :
#    statements-to-execute-when-test-expression-is-False
#    statements-to-execute-when-test-expression-is-False
#
# An if test block can be followed by an alternative test using the elif keyword
# (“else if ”) that offers statements to be executed when the alternative test
# succeeds. This too must be aligned with the if keyword, followed by a : colon,
# and its statements indented. A final else keyword can then be added to offer
# alternative statements to execute when the test fails. The syntax for the complete
# if-elif-else structure looks like this:
# 
# if test-expression-1 :
#   statements-to-execute-when-test-expression-1-is-True
#   statements-to-execute-when-test-expression-1-is-True
# elif test-expression-2 :
#   statements-to-execute-when-test-expression-2-is-True
#   statements-to-execute-when-test-expression-2-is-True
# else :
#   statements-to-execute-when-test-expressions-are-False
#   statements-to-execute-when-test-expressions-are-False
#
# Note: Indentation of code is very important in Python as it identifies code blocks to the
# interpreter – other programming languages use braces.
#
# Note: The if: elif: else: sequence is the Python equivalent of the switch or case
# statements found in other languages.

# Start a new Python script by initializing a variable with user input of an integer value
num = int(input('Please enter a number: '))

# Next, test the variable and display an appropriate response
if num > 5: 
  print('Number Exceeds 5')
elif num < 5:
  print('Number Is Less Than 5')
else:
  print('Number Is 5')

# Now, test the variable again using two expressions and display a response only upon success
if num > 7 and num < 9 :
  print('Number Is 8')
if num == 1 or num == 3 :
  print('Number Is 1 Or 3')

# Save the file in your scripts directory, then open a Command Prompt window there and run this 
# program – to see conditional branching

# Note: The user input is read as a string value by default, so must be cast as an int data type
# with int() for arithmetical comparison.

# Note: The and keyword ensures the evaluation is True only when both tests succeed, whereas the or 
# keyword ensures the evaluation is True when either test succeeds.

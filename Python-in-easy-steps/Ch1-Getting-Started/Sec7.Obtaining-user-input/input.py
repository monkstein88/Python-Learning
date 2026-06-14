# Obtaining user input
#
# Just as a data value can be assigned to a variable in a Python script, a user-
# specified value can be assigned to a variable with the Python 'input()' function.
# This accepts a string within its parentheses that will prompt the user for input by
# displaying that string then wait to read a line of input.
#
# User input is read as a text string, even when it’s numeric, and can be assigned to
# a variable using the = assignment operator as usual. The value assigned to any
# variable can be displayed by specifying the variable name to the 'print()' function –
# to reference that variable’s stored value.
#
# Multiple values to be displayed can be specified to the 'print()' function as a
# comma-separated list within its parentheses.

# Launch a plain text editor, then declare and initialize a variable by
# requesting user input
# Initialize variable with a user-specified value.
user = input('I am Python. What is your name? : ')

# Next, display a response message confirming the input by referencing the
# stored user name.
# Output a string and a variable value
print('Welcome', user)

# Now, save the file in your scripts directory then open a Command
# Prompt window there and run this program – enter your name, then hit
# Return to see the response message include your name

# Tip: Notice that the prompt string ends with a space that is displayed in output – so
#      the user entry is separated from the colon when typed in.

# When multiple values are specified to the 'print()' function it will display each
# value in output separated by a single space by default. An alternative separator
# can, however, be specified by adding a 'sep' parameter to the comma-separated
# list. For example, 'sep = '*'' will display each value in output separated by an
# asterisk character.

# Output displayed by the 'print()' function will, by default, add an invisible '\n'
# newline character at the end of the line to automatically move the print head to
# the next line. An alternative line ending can, however, be specified by adding an
# end parameter to the comma-separated list. For example, 'end = '!'' will display each
# value in output then end the line with an exclamation mark.

# Edit the script to declare and initialize a second variable by requesting
# more user input
# Initialize another variable with a user-specified value. 
lang = input('Favorite programming language? : ')

# Next, display a response message confirming the input by referencing the
# stored language name – and specifying a custom separator and a custom
# line ending
# Output a string and a variable value 
print(lang,'Is','Fun',sep='*',end='!\n')

# Note: You can explicitly specify a newline to the end parameter; for example,
# 'end='!\n' adds both an exclamation mark and a newline character.

# Note: You can include space characters around the separator character for clarity – like
# those shown around the asterisk character in this example.
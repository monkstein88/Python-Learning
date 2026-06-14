# Adding placeholders
#
# The Python 'pass' keyword is useful when writing program code as a temporary
# placeholder that can be inserted into the code at places where further code needs
# to be added later. The pass keyword is inserted where a statement is required
# syntactically, but it merely performs a “null” operation – when it is executed
# nothing happens and no code needs to be executed. This allows an incomplete
# program to be executed for testing by simulating correct syntax so the interpreter
# does not report errors.
#
# Start a new Python script by initializing a variable with a Boolean value,
# then add an incomplete conditional test
#
# bool = True
# if bool :
#   print('Python In Easy Steps')
# else :
#   # Statements to be inserted here.
#
# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to see the interpreter report an error
#
# Replace the comment with the pass keyword then save the file and run the
# program again – to see the program execute as the interpreter does not
# now find an error
#
# bool = True 
# if bool: 
#   print('Python In Easy Sterps')
# else: 
#   pass 
#
# In loop structures it is important not to confuse the 'pass' keyword, which allows
# the interpreter to process all subsequent statements on that iteration, with the
# 'continue' keyword, which skips subsequent statements on that iteration of the loop
# only.

# Start a new Python script by initializing a variable with a string value
title = '\nPython In Easy Steps'

# Next, add a loop to print each character of the string
for char in title : print(char,end='')

# Now, add a loop that prints each string character but replaces any ‘y’ character then skips to the next iteration
for char in title : 
  if char == 'y':
    print('*',end='')
    continue
  print(char,end='')

# Finally, add a loop that prints each string character but inserts an asterisk before each ‘y’ character
for char in title:
  if char == 'y' : 
    print('y',end='')
    pass 
  print(char,end='')

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see a different output from each loop

# Note: In a loop, the continue keyword continues on the next iteration, whereas the pass
# keyword passes on to the next statement of the same iteration.
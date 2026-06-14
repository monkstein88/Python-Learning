# Interrogating the system
# 
# Python includes “sys” and “keyword” modules that are useful for interrogating
# the Python system itself. The keyword module contains a list of all Python
# keywords in its 'kwlist' attribute, and provides an 'iskeyword()' method if you want to
# test a word.
# 
# You can explore the many features of the “sys” module, and indeed any feature
# of Python, using the Interactive Mode help system. Just type 'help()' at the >>>
# prompt to start the help system, then type 'sys' at the 'help>' prompt that appears.
# Perhaps most usefully, the “sys” module has attributes that contain the Python
# version number, interpreter location on your system, and a list of all directories
# where the interpreter seeks module files – so if you save module files in any of
# these directories you can be sure the interpreter will find them.

# Start a new Python script by importing the “sys” and “keyword” modules to make their features available
import sys, keyword

# Next, add a statement to display the Python version
print('Python Version: ', sys.version)

# Now, add a statement to display the actual location on your system of the Python interpreter
print('Python Interpreter Location: ', sys.executable)

# Then, add statements to display a list of all directories where the Python interpreter looks for module files
print('Python Module Search Path: ')
for dir in sys.path:
  print(dir)

# Finally, add statements to display a list of all the Python keywords
print('Python Keywords: ')
for word in keyword.kwlist:
  print(word)

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see details of the Python version on your system

# Note: The first item on the Python search path is your current directory – so any file within there, or within any
# subdirectories you make there, will be found by the Python interpreter.

# Note: Spend a little time with the Interactive Mode help utility to discover lots more about Python.


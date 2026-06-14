# Reading and writing files
#
# Once a file has been successfully opened it can be read or added to, or new text
# can be written in the file, depending on the mode specified in the call to the
# open() method. Following this, the open file must then always be closed by calling
# the close() method.
#
# As you might expect, the read() method returns the entire content of the file, and
# the write() method adds content to the file.
#
# You can quickly and efficiently read the entire contents in a loop, iterating line
# by line.


# Start a new Python script by initializing a variable with a concatenated
# string containing newline characters
poem =  "I never saw a man who looked\n"
poem += "With such a wistful eye\n"
poem += "Upon that little tent of blue\n"
poem += "Which prisoners call the sky\n"

# Next, add a statement to create a file object for a new text file named
# “poem.txt” to write content into
file = open('poem.txt','w')

# Now, add statements to write the string contained in the variable into the
# text file, then close that file
file.write(poem)
file.close()

# Then, add a statement to create a file object for the existing text file
# “poem.txt” to read from
file = open('poem.txt','r')

# Now, add statements to display the contents of the text file, then close
# that file
for line in file:
  print(line,end='')
file.close()

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see the file get created then read out to display

# > py .\file.py
# I never saw a man who looked
# With such a wistful eye
# Upon that little tent of blue
# Which prisoners call the sky

# Note: Writing to an existing file will automatically overwrite its contents!

# Launch the Notepad text editor to confirm the new text file exists and 
# reveal its contents written by the program
#
# Now, add statements at the end of the program to append a citation to the
# text file then save the script file again
file = open('poem.txt','a')
file.write('(Oscar Wilde)')
file.close()

# Run this program again to re-write the text file then view its contents in
# Notepad – to see the citation now appended after the original text content

# Note: Suppress the default newline provided by the print() function where the strings
# themselves contain newlines.

# Note: You can also use the file object’s readlines() method that returns a list of all
# lines in a file – one line per element.
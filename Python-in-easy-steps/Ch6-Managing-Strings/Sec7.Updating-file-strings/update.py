# Updating file strings
# 
# A file object’s read() method will, by default, read the entire contents of the file
# from the very beginning, at index position zero, to the very end – at the index
# position of the final character. Optionally, the read() method can accept an integer
# argument to specify how many characters it should read.
# 
# The position within the file, from which to read or at which to write, can be
# finely controlled using the file object’s seek() method. This accepts an integer
# argument specifying how many characters to move position as an offset from the
# start of the file.
# 
# The current position within a file can be discovered at any time by calling the
# file object’s tell() method to return an integer location.
#
# When working with file objects it is good practice to use the Python 'with'
# keyword to group the file operational statements within a block. This technique
# ensures that the file is properly closed after operations end, even if an exception
# is raised on the way, and is much shorter than writing equivalent try except blocks.

# Start a new Python script by assigning a string value to a variable
# containing text to be written in a file
text = 'The political slogan "Workers of the World Unite!" is from the Communist Manifesto.'

# Next, add statements to write the text string into a file and display the
# file’s current status in the “with” block
with open('update.txt','w') as file:
  file.write(text)
  print('\nFile Now Closed?:',file.closed)

# Now, add a non-indented statement after the “with” code block to display
# the file’s new status
print('File Now Closed?',file.closed)

# Then, re-open the file and display its contents to confirm it now contains
# the entire text string
with open('update.txt','r+') as file:
  text = file.read()
  print('\nString:',text)

  # Next, add indented statements to display the current file position, then
  # reposition and display that new position
  print('\nPosition In File Now:',file.tell())
  position = file.seek(33)
  print('Position In File Now:',file.tell())

  # Now, add an indented statement to overwrite the text from the current file
  # position
  file.write('All Lands')

  # Then, add indented statements to reposition in the file once more and
  # overwrite the text from the new position
  file.seek(59)
  file.write('the tombstone of Karl Marx.')

  # Finally, add indented statements to return to the start of the file and
  # display its entire updated contents
  file.seek(0)
  text = file.read()
  print('\nString:',text)

# Save the file to your scripts directory, then open a Command Prompt
# window there and run this program – to see the file strings get updated

# > py .\update.py
#
# File Now Closed?: False
# File Now Closed? True
#
# String: The political slogan "Workers of the World Unite!" is from the Communist Manifesto.
#
# Position In File Now: 83
# Position In File Now: 33
#
# String: The political slogan "Workers of All Lands Unite!" is from the tombstone of Karl Marx.

# Note: The seek() method may, optionally, accept a second argument value of 0, 1, or 2
# to move the specified number of characters from the start, current, or end
# position respectively – zero is the default start position.

# As with strings, the first character in a file is at index position zero – not at index
# position one.
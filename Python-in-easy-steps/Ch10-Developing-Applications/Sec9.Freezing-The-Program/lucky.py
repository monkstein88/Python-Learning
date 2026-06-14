# Freezing the program
#
# Applications developed in the Python language can be frozen for Windows,
# Linux, and Mac systems using the PyInstaller tool, introduced here, to create a
# single standalone executable file. Apps that require the inclusion of additional
# files, such as image files, require the script file to be modified so the PyInstaller
# tool can readily locate them at their absolute address:

# Import all OS-related featues from the "os" module 
import os
import sys
# Launch a plain text editor, then begin a Python program by importing all
# features from the “tkinter” module
# Widgets:
from tkinter import *

# Open the lotto.py program file and add this utility function definition at the
# very start of the script
def resource_path(relative_path):
  absolute_path = os.path.abspath(__file__)
  root_path = os.path.dirname(absolute_path)
  base_path = getattr(sys,'_MEIPASS',root_path)
  return os.path.join(base_path,relative_path)

# Next, add statements to create a window object and an image object
window = Tk()
# Modify the assignment to the 'img' variable – to identify the image file’s
# location using the added utility function
img = PhotoImage(file = resource_path('logo.gif'))

# Now, add statements to create all the necessary widgets
imgLbl = Label(window, image=img)
label1 = Label(window, relief='groove',width=2)
label2 = Label(window, relief='groove',width=2)
label3 = Label(window, relief='groove',width=2)
label4 = Label(window, relief='groove',width=2)
label5 = Label(window, relief='groove',width=2)
label6 = Label(window, relief='groove',width=2)
getBtn = Button(window)
resBtn = Button(window)

# Then, add the widgets to the window using the grid layout manager –
# ready to receive arguments to specify how the widgets should be
# positioned at the design stage next
# Geometry:
imgLbl.grid(row=1,column=1,rowspan=2) # Position the Label containing the logo in the first column of the first 
                                      # row, and have it span across the second row
label1.grid(row=1,column=2,padx=10) # Next, position a Label in the second column of the first row, and add 10
                                    # pixels of padding to its left and right
label2.grid(row=1,column=3,padx=10) # Now, position a Label in the third column of the first row, and add 10
                                    # pixels of padding to its left and right
label3.grid(row=1,column=4,padx=10) # Position a Label in the fourth column of the first row, and add 10 pixels
                                    # of padding to its left and right
label4.grid(row=1,column=5,padx=10) # Position a Label in the fifth column of the first row, and add 10 pixels of
                                    # padding to its left and right
label5.grid(row=1,column=6,padx=10) # Position a Label in the sixth column of the first row, and add 10 pixels of
                                    # padding to its left and right
label6.grid(row=1,column=7,padx=(10,20)) # Position a Label in the seventh column of the first row, then add 10
                                         # pixels of padding to the left side of the Label and 20 pixels of padding to
                                         # the right side of the Label
getBtn.grid(row=2,column=2,columnspan=4) # Next, position a Button in the second column of the second row, and
                                         # have it span across four columns
resBtn.grid(row=2,column=6,columnspan=2) # Now, position a Button in the sixth column of the second row, and have it
                                         # span across two columns

# Tip: The grid layout manager’s 'rowspan' and 'columnspan' properties work like the
#      HTML 'rowspan' and 'colspan' table cell attributes.


# Modify the program here by inserting a new section just before the final
# loop statement, which begins with a statement specifying a window title
# Static Properties:
window.title("Lotto Number Picker") 
# Next, add a statement to prevent the user resizing the window along both
# the X axis and the Y axis – this will disable the window’s “resize” button
window.resizable(0,0)
# Now, add a statement to specify text to appear on the face of the first
# Button widget
getBtn.configure(text="Get My Lucky Numbers")
# Then, add a statement to specify text to appear on the face of the second
# Button widget
resBtn.configure(text="Reset")

# Modify the program on the facing page by inserting another new section
# just before the final loop statement, which specifies that each small
# empty Label should initially display an ellipsis
# Initial Properties:
label1.configure(text="...")
label2.configure(text="...")
label3.configure(text="...")
label4.configure(text="...")
label5.configure(text="...")
label6.configure(text="...")
# Next, add a statement to specify that the second Button widget should
# initially be disabled
resBtn.configure(state=DISABLED)

# Modify the program here by inserting one more new section just before
# the final loop statement, which begins by making the sample() function
# available from the “random” module
# Dynamic Properties:
from random import sample
# Next, define a function that generates and assigns six unique random
# numbers to the small Labels and reverses the state of both Buttons
def pick():
  nums = sample(range(1,59),6)
  label1.configure(text=nums[0])
  label2.configure(text=nums[1])
  label3.configure(text=nums[2])
  label4.configure(text=nums[3])
  label5.configure(text=nums[4])
  label6.configure(text=nums[5])
  getBtn.configure(state=DISABLED)
  resBtn.configure(state=NORMAL)  
# Now, define a function to display an ellipsis on each small Label and
# revert both Buttons to their initial states
def reset():
  label1.configure(text="...")
  label2.configure(text="...")
  label3.configure(text="...")
  label4.configure(text="...")
  label5.configure(text="...")
  label6.configure(text="...")
  getBtn.configure(state=NORMAL)
  resBtn.configure(state=DISABLED)
# Then, add statements to nominate the relevant function to be called when
# each Button is pressed by the user
getBtn.configure(command=pick)
resBtn.configure(command=reset)

# Finally, add a loop statement to sustain the window
# Sustain window:
window.mainloop()

# Save the modified file as “lucky.py” in your MyScripts folder, then open
# a Command Prompt in that folder
#
# Begin a command with 'pyinstaller --onefile --noconsole' to instruct PyInstaller to
# create a single file, and to prevent the program also opening a console
# window
# 
# Continue the command with '--add-binary logo.gif;.' to include the image file
# in the single executable
# 
# Complete the command with the 'lucky.py' script name – so the command
# now looks like that on the opposite page
# 
# Note: Execute the below from normal Windows Command Prompt, not within one embedded in an IDE (Visual Studio Code, etc.)
# > pyinstaller --onefile --noconsole --add-binary logo.gif;. lucky.py
#
# Note: The file attribute is preceded by TWO _ underscore characters and followed by
#       TWO _ underscore characters.
#
# When you are satisfied that the command is correct, hit Enter to create
# the standalone executable (.exe) file
#
# PyInstaller creates two folders named “build” and “dist” within your
# MyScripts folder. The standalone executable file can be found in the
# “dist” folder
# 
# The executable file can be distributed to other users who do not have
# Python installed, and the program can be run from a command line or by
# double-clicking its file icon
#
# Note: The items following the '--add-binary' argument specify the file name (logo.gif)
# and desired destination (. for current directory) separated by a ; semicolon
# character. Unix systems must use a : colon character as this separator.
#
# Tip: PyInstaller bundles a copy of all files required by the script (including the
# Python interpreter) into one executable file. This means its requirements may
# vary. For help and more details please refer to the PyInstaller Manual at
# 'pyinstaller.readthedocs.io'
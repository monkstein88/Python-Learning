# Gathering entries
# 
# An Entry widget provides a single-line input field in an application where the
# program can gather entries from the user. An entry object is created by
# specifying the name of its parent container, such as a window or frame name,
# and options as arguments to an Entry() constructor. Each option is specified as an
# option=value pair. Popular options are listed below, together with a brief
# description:
# 
#     Option:                                    Description:
# bd                                   Border width in pixels (default is 2)
# bg                                   Background color
# fg                                   Foreground color used to render the text
# font                                 Font for the text
# highlightcolor                       Border color when in focus
# selectbackground                     Background color of selected text
# selectforeground                     Foreground color of selected text
# show                                 Hide password characters with show=’*’
# state                                Enabled status of NORMAL or DISABLED
# width                                Entry width in letters
#
# Multiple widgets can be grouped in frames for better positioning. A frame object
# is created by specifying the name of the window to a Frame() constructor. The
# frame’s name can then be specified as the first argument to the widget
# constructors to identify it as that widget’s container.
#
# Note: Use the Text widget instead of an Entry widget if you want to allow the user to
#       enter multiple lines of text.
#
# When actually adding widgets to the frame you can specify which side to pack
# them to in the frame with TOP, BOTTOM, LEFT, or RIGHT constants. For example,
# entry.pack( side=LEFT ).
# 
# Typically, an entry widget will appear alongside a label describing the type of
# input expected there from the user, or alongside a button widget that the user can
# click to perform some action on the data they have entered, so positioning in a
# frame is ideal.
# 
# Data currently entered into an entry widget can be retrieved by the program
# using that widget’s get() method.

# Start a new Python program by making GUI features available and
# messagebox features available as a short alias
from tkinter import *
import tkinter.messagebox as box

# Next, create a window object and specify a title
window = Tk()
window.title('Entry Example')

# Now, create a frame to contain an entry field for input
frame = Frame(window)
entry = Entry(frame)

# Then, add a function to display data currently entered
def dialog():
  box.showinfo('Greetings!','Welcome'+ ' ' + entry.get())

# Now, create a button to call the function when clicked
btn = Button(frame,text='Enter Name',command=dialog)

# Add the button and entry to the frame at set sides
btn.pack(side=RIGHT,padx=5)
entry.pack(side=LEFT)
frame.pack(padx=20,pady=20)

# Finally, add the loop to capture this window’s events
window.mainloop()

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program with the command python tk_entry.py –
# enter your name and click the button to see a greeting message appear

# Note: Use a 'Label' widget instead of an 'Entry' widget if you want to display text that the
#       user cannot edit.
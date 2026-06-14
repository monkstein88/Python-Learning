# Polling radio buttons
# 
# A Radiobutton widget provides a single item in an application that the user may
# select. Where a number of radio buttons are grouped together, the user may only
# select any one item in the group. With tkinter, radio button objects are grouped
# together when they nominate the same control variable object to assign a value
# to upon selection. An empty string variable object can be created for this purpose
# using the StringVar() constructor or an empty integer variable object using the
# IntVar() constructor.
#
# Note: You cannot use a regular variable to store values assigned from a radio button
#       selection – it must be an object.
#
# A radio button object is created by specifying four arguments to a Radiobutton()
# constructor: 
#
# • Name of the parent container, such as the frame name.
#
# • Text for a display label, specified as a text=text pair.
# 
# • Control variable object, specified as a variable=variable pair.
# 
# • Value to be assigned, specified as a value=value pair.
#
# Each radio button object has a select() method that can be used to specify a default
# selection in a group of radio buttons when the program starts. A string value
# assigned by selecting a radio button can be retrieved from a string variable
# object by its get() method.
#

# Start a new Python program by making GUI features available and
# messagebox features available as a short alias
from tkinter import *
import tkinter.messagebox as box

# Next, create a window object and specify a title
window = Tk()
window.title('Radio Button Example')

# Now, create a frame to contain widgets
frame = Frame(window)

# Then, construct a string variable object to store a selection
book = StringVar()

# Next, create three radio button widgets whose value will be assigned to
# the string variable upon selection
radio_1 = Radiobutton(frame,text='HTML5',variable=book,value='HTML5 in easy steps')
radio_2 = Radiobutton(frame,text='CSS3',variable=book,value='CSS3 in easy steps')
radio_3 = Radiobutton(frame,text='JS',variable=book,value='JavaScript in easy steps')

# Now, add a statement to specify which radio button will be selected by
# default when the program starts
radio_1.select()

# Then, add a function to display a radio button selection and a button to
# call this function
def dialog():
  box.showinfo('Selection','Your Choice:\n' + book.get())
btn = Button(frame,text='Choose',command=dialog)

# Add the push button and radio buttons to the frame
btn.pack(side=RIGHT,padx=5)
radio_1.pack(side=LEFT)
radio_2.pack(side=LEFT)
radio_3.pack(side=LEFT)
frame.pack(padx=30,pady=30)

# Finally, add the loop to capture this window’s events
window.mainloop()

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program with the command python tk_radio.py –
# choose an option and click the button to see your choice confirmed

# Note: A Radiobutton object has a deselect() method that can be used to cancel a selection
#       programmatically.

# Listing options
# 
# A Listbox widget provides a list of items in an application from which the user
# can make a selection. A listbox object is created by specifying the name of its
# parent container, such as a window or frame name, and options as arguments to a
# Listbox() constructor. Popular options are listed below, together with a brief
# description:
#
#        Option:                                  Description:
# bd                                    Border width in pixels (default is 2)
# bg                                    Background color
# fg                                    Foreground color used to render the text
# font                                  Font for the text
# height                                Number of lines in list (default is 10)
# selectbackground                      Background color of selected text
# selectmode                            SINGLE (the default) or MULTIPLE selections
# width                                 Listbox width in letters (default is 20)
# yscrollcommand                        Attach to a vertical scrollbar
#
# Note: With Tkinter, a scrollbar is a separate widget that can be attached to Listbox,
#       Text, Canvas and Entry widgets.
#
# Items are added to the listbox by specifying a list index number and the item
# string as arguments to its insert() method.
# 
# You can retrieve any item from a listbox by specifying its index number within
# the parentheses of its get() method. Usefully, a listbox also has a curselection()
# method that returns the index number of the currently-selected item, so this can
# be supplied as the argument to its get() method to retrieve the current selection.

# Start a new Python program by making GUI features available and
# messagebox features available as a short alias
from tkinter import * 
import tkinter.messagebox as box

# Next, create a window object and specify a title
window = Tk()
window.title('Listbox Example')

# Now, create a frame to contain widgets
frame = Frame(window)

# Create a listbox widget offering three list items
listbox = Listbox(frame)
listbox.insert(1,'HTML5 in easy steps')
listbox.insert(2,'CSS3 in easy steps')
listbox.insert(3,'JavaScript in easy steps')

# Next, add a function to display a listbox selection
def dialog():
  box.showinfo('Selection','Your Choice:' + ' ' + listbox.get(listbox.curselection()))

# Now, create a button to call the function when clicked
btn = Button(frame,text='Choose',command = dialog)

# Then, add the button and listbox to the frame at set sides
btn.pack(side=RIGHT,padx=5)
listbox.pack(side=LEFT)
frame.pack(padx=30,pady=30)

# Finally, add the loop to capture this window’s events
window.mainloop()

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program with the command python tk_listbox.py–
# select an option and click the button to see your selection confirmed

# Note: If the selectmode is set to MULTIPLE, the curselection() method returns a tuple of the
#       selected index numbers.
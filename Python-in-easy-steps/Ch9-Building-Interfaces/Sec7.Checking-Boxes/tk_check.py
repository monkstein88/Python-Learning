# Checking boxes
# 
# A Checkbutton widget provides a single item in an application that the user may
# select. Where a number of check buttons appear together the user may select one
# or more items. Check button objects nominate an individual control variable
# object to assign a value to whether checked or unchecked. An empty string
# variable object can be created for this using the StringVar() constructor or an
# empty integer variable object using the IntVar() constructor.
# 
# A check button object is created by specifying five arguments to a Checkbutton()
# constructor:
# 
# • Name of the parent container, such as the frame name.
# 
# • Text for a display label, as a text=text pair.
# 
# • Control variable object, as a variable=variable pair.
# 
# • Value to assign if checked, as an onvalue=value pair.
# 
# • Value to assign if unchecked, as an offvalue=value pair.
# 
# An integer value assigned by a check button can be retrieved from a integer
# variable object by its get() method.

# Start a new Python program by making GUI features available and
# messagebox features available as a short alias
from tkinter import * 
import tkinter.messagebox as box 

# Next, create a window object and specify a title
window = Tk()
window.title('Check Button Example')

# Now, create a frame to contain widgets
frame = Frame(window)

# Then, construct three integer variable objects to store values
var_1 = IntVar()
var_2 = IntVar()
var_3 = IntVar()

# Create three check button widgets whose values will be assigned to the
# integer variable whether checked or not
book_1 = Checkbutton(frame,text='HTML5',variable=var_1,onvalue=1,offvalue=0)
book_2 = Checkbutton(frame,text='CSS3',variable=var_2,onvalue=1,offvalue=0)
book_3 = Checkbutton(frame,text='JS',variable=var_3,onvalue=1,offvalue=0)

# Next, add a function to display a check button selection
def dialog():
  str='Your Choice:'
  if(var_1.get()==1): str+='\nHTML5 in easy steps'
  if(var_2.get()==1): str+='\nCSS3 in easy steps'
  if(var_3.get()==1): str+='\nJavaScript in easy steps'
  box.showinfo('Selection',str)

# Now, create a button to call the function when clicked
btn = Button(frame,text='Choose',command=dialog)

# Then, add the push button and check buttons to the frame
btn.pack(side=RIGHT,padx=5)
book_1.pack(side=LEFT)
book_2.pack(side=LEFT)
book_3.pack(side=LEFT)
frame.pack(padx=30,pady=30)

# Finally, add the loop to capture this window’s events
window.mainloop()

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program with the command python tk_check.py –
# check some boxes and click the button to see your selection confirmed

# Note: A Checkbutton object has select() and deselect() methods that can be used to turn the
#       state on or off. For example, check_1.select().
#
# Note: The state of any Checkbutton object can be reversed by calling its toggle()
#       method.

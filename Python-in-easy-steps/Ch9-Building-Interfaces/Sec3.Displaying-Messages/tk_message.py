# Displaying messages
# 
# A program can display messages to the user by calling methods provided in the
# “tkinter.messagebox” module. This must be imported separately and its lengthy
# name can, usefully, be assigned a short alias by an import as statement.
# 
# A message box is created by supplying a box title and the message to be
# displayed as the two arguments to one of these methods:
#
# Method:                    Icon:                     Buttons:
# showinfo()                                           OK
# showwarning()                                        OK 
# showerror()                                          OK
# askquestion()                                        Yes (returns the string 'yes') and 
#                                                      No (returns the string 'no')
# askokcancel()                                        OK (returns 1) and Cancel
# askyesno()                                           Yes (returns 1) and No
# asktetrycancel()                                     Retry (returns 1) and Cancel 
#
# Note: Only the askquestion() method returns two values – the askyesno() No button and
#       both Cancel buttons return nothing.
# 
# Those methods that produce a message box containing a single OK button return
# no value when the button gets clicked by the user. Those that do return a value
# can be used to perform conditional branching by testing that value.

# Start a new Python program by making GUI features available and
# messagebox features available as a short alias
from tkinter import * 
import tkinter.messagebox as box

# Next, create a window object and specify a title
window = Tk()
window.title('Message Box Example')

# Add a function to display various message box 
def dialog():
  var = box.askyesno('Message Box','Proceed?')
  if var == 1:
    box.showinfo('Yes Box','Proceeding...') 
  else: 
    box.showwarning('No Box','Cancelling...')

# Then, create a button to call the function when clicked
btn = Button(window,text='Click',command=dialog)

# Add the button to the window with positional padding
btn.pack(padx=150,pady=50)

# Finally, add the loop to capture this window’s events
window.mainloop()

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program with the command python tk_message.py
# – click the button to see the message boxes appear

# Note: Options can be added as a third argument to these method calls. For example,
#       add type=‘abortretryignore’ to get three buttons.
# Responding to buttons
# 
# A Button widget provides a graphical button in an application window that may
# contain either text or an image to convey the button’s purpose. A button object is
# created by specifying the window name and options as arguments to a 'Button()'
# constructor. Each option is specified as an option=value pair. The 'command' option
# must always specify the name of a function or method to call when the user
# clicks that button. The most popular options are listed below, together with a
# brief description:
#
#     Option:                                    Description:
# activebackground                 Background color when the cursor is over
# activeforeground                 Foreground color when the cursor is over
# bd                               Border width in pixels (default is 2)
# bg                               Background color
# command                          Function to call when clicked
# fg                               Foreground color
# font                             Font for button label
# height                           Button height in text lines, or pixels for images
# highlightcolor                   Border color when in focus
# image                            Image to be displayed instead of text
# justify                          Multiple text lines as LEFT, CENTER, or RIGHT
# padx                             Horizontal padding
# pady                             Vertical padding
# relief                           Border style of SUNKEN, RIDGE, RAISED or GROOVE
# state                            Enabled status of NORMAL or DISABLED
# underline                        Index number in text of character to underline
# width                            Button width in letters, or pixels for images
# wraplength                       Length at which to wrap text
#
# The values assigned to other options determine the widget’s appearance. These
# can be altered by specifying a new option=value pair as an argument to the
# widget’s configure() method. Additionally, a current option value can be retrieved
# by specifying its name as a string argument to the widget’s cget() method.
#
# Note: You can also call a button’s invoke() method to, in turn, call the function
#       nominated to its command option.

# Start a new Python script by making GUI features available then create a
# window and specify a title
from tkinter import *
window = Tk()
window.title("Button Example")

# Next, create a button to exit the program when clicked
btn_end = Button(window, text='Close', command=exit) 

# Now, add a function to toggle the window’s background color when
# another button gets clicked
def tog():
  if(window.cget('bg') == 'yellow'):
    window.configure(bg='gray')
  else: 
    window.configure(bg='yellow')

# Then, create a button to call the function when clicked
btn_tog = Button(window, text='Switch', command=tog)

# Add the buttons to the window with positional padding
btn_end.pack(padx=150,pady=20)
btn_tog.pack(padx=150,pady=20)

# Finally, add the loop to capture this window's events
window.mainloop()

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program with the command python tk_button.py –
# click the button to see the window’s background color change

# Note: Only the function name is specified to the command option. Do not add trailing
#       parentheses in the assignment.

# Note: The ‘gray’ color is the original default color of the window.

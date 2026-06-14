# Planning the program
# 
# When creating a new graphical application it is useful to first spend some time
# planning its design. Clearly define the program’s precise purpose, decide what
# application functionality will be required, then decide what interface widgets
# will be needed.
# 
# A plan for a simple application to pick numbers for a lottery entry might look
# like this:
# Program purpose
#   • The program will generate a series of six unique random numbers in the
#     range 1-59 and have the ability to be reset.
# 
# Functionality required
#   • A function to generate and display six unique random numbers.
#   • A function to clear the last six random numbers from display.
# 
# Interface widgets needed
#   • One non-resizable window to contain all other widgets and to display the
#     application title.
#   • One Label widget to display a static application logo image – just to enhance
#     the appearance of the interface.
#   • Six Label widgets to dynamically display the generated series of unique
#     random numbers – one number per Label.
#   • One Button widget to generate and display the numbers in the Label widgets
#     when this Button gets clicked. This Button will not be enabled when the
#     numbers are on display.
#   • One Button widget to clear the numbers on display in the Label widgets when
#     this Button gets clicked. This Button will not be enabled when the numbers
#     are not on display.
# 
# Having established a program plan means you can now produce the application
# basics by creating all the necessary widgets.
#
# Tip: Toggle the value of a 'Button' widget’s state property from 'NORMAL' to
#      'DISABLED' to steer the user – in this case the application must be reset before a
#      further series of unique random numbers can be generated.

# Launch a plain text editor, then begin a Python program by importing all
# features from the “tkinter” module
# Widgets:
from tkinter import *

# Next, add statements to create a window object and an image object
window = Tk()
img = PhotoImage(file = "logo.gif")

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
imgLbl.grid()
label1.grid()
label2.grid()
label3.grid()
label4.grid()
label5.grid()
label6.grid()
getBtn.grid()
resBtn.grid()

# Finally, add a loop statement to sustain the window
# Sustain window:
window.mainloop()

# Save the file, then execute the program – to see the window appear
# containing all the necessary widgets

# Info: The 'relief' property specifies a border style, and the 'width' property specifies the
#       label width in character numbers.

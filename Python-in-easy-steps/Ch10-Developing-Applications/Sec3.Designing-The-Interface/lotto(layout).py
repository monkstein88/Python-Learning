# Designing the interface
# 
# Having created all the necessary widgets in the previous section (Sec2.), you can 
# now design the interface layout by adding arguments to specify how the widgets should 
# be positioned. A horizontal design will position the logo Label on the left, and on 
# its right all six other Labels in a row with both Buttons below this. The grid layout
# manager, which positions widgets in rows and columns, can easily produce this design by
# allowing the logo Label to span a row containing all six other Labels and also a
# row containing both Buttons. One Button can span four columns and the other
# Button can span two columns, arranged like this:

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
imgLbl.grid(row=1, column=1, rowspan=2) # Edit the program started here – firstly by positioning the Label 
                                        # containing the logo in the first column of the first row, and have it span
                                        # across the second row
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

# Finally, add a loop statement to sustain the window
# Sustain window:
window.mainloop()

# Save the file, then execute the program – to see the window appear
# containing all the necessary widgets now arranged in your grid layout
# design

# The window size is automatically adjusted to suit the grid contents, and the
# Button widgets are automatically centered in the spanned column width.
#
# Tip: Additional padding to the right of the Label in the final column of the first row
#      extends the window width to simply create a small right-hand margin area.
#
# Tip: The Buttons will expand to fit static text that will appear on each Button face –
#      specified in the next stage.

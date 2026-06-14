# Adding images
# 
# With the tkinter module, images in GIF or PGM/PPM file formats can be
# displayed on Label, Button, Text and Canvas widgets using the PhotoImage()
# constructor to create image objects. This simply requires a single file= argument
# to specify the image file. Interestingly, it also has a subsample() method that can
# scale down a specified image by stating a sample value to x= and y= arguments.
# For example, values of x=2, y=2 samples every second pixel – so the image object
# is half-size of the original.
# 
# Once an image object has been created, it can be added to a Label or Button
# constructor statement by an image= option.
# 
# Text objects have an image_create() method with which to embed an image into the
# text field. This requires two arguments to specify location and image=. For
# example, ‘1.0’ specifies the first line and first character.
# 
# Canvas objects have a create_image() method that requires two arguments to
# specify location and image=. Here, the location sets the x,y coordinates on the
# canvas at which to paint the image.

# Start a new Python program by making GUI methods and attributes
# available, then create a window object and specify a title
from tkinter import *
window = Tk()
window.title('Image Example')

# Now, create an image object from a local image file
img = PhotoImage(file='python.gif')

# Then, create a label object to display the image above a colored
# background
label = Label(window,image=img,bg='yellow')

# Create a half-size image object from the first image object
small_img = PhotoImage.subsample(img,x=2,y=2)

# Now, create a button to display the small image
btn = Button(window,image=small_img)

# Note: The PhotoImage class also has a zoom() method that will double the image size
#       with the same x=2,y=2 values.

# Create a text field and embed the small image, then insert some text after
# it
txt = Text(window,width=25,height=7)
txt.image_create('1.0',image=small_img)
txt.insert('1.1','Python Fun!')

# Create a canvas and paint the small image above a colored background,
# then paint a diagonal line over the top of it
can = Canvas(window,width=100,heig=100,bg='cyan')
can.create_image((50,50),image=small_img)
can.create_line(0,0,100,100,width=25,fill='yellow')

# Then, add the widgets to the window
label.pack(side=TOP)
btn.pack(side=LEFT,padx=10)
txt.pack(side=LEFT)
can.pack(side=LEFT,padx=10)

# Finally, add the loop to capture this window's events
window.mainloop()

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program with the command python tk_image.py –
# to see the image

# Note: Notice that the Text method is image_create() but the Canvas method is create_
#       image() – similar yet different.

# Note: Text and Canvas widgets are both powerful and flexible – discover more at
#       docs.python.org/3.7/library/tkinter.html

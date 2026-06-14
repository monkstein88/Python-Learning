# Addressing class attributes
# 
# An attribute of a class instance can be added, modified, or removed at any time
# using dot notation to address the attribute. Making a statement that assigns a
# value to an attribute will update the value contained within an existing attribute
# or create a new attribute of the specified name containing the assigned value:
# 
# instance-name.attribute-name = value
# del instance-name.attribute-name
# 
# Alternatively, you can use the following Python built-in functions to add,
# modify, or remove an instance variable:
# 
# • getattr( instance-name , ‘attribute-name‘ ) – return the attribute value of the class
#   instance.
# 
# • hasattr( instance-name , ‘attribute-name‘ ) – return True if the attribute value exists in
#   the instance, otherwise return False.
# 
# • setattr( instance-name , ‘attribute-name‘ , value ) – update the existing attribute value
#   or create a new attribute in the instance.
# 
# • delattr( instance-name , ‘attribute-name‘ ) – remove the attribute from the instance.
# 
# The name of attributes automatically supplied by Python always begin with an
# underscore character to notionally indicate “privacy”-o these should not be
# modified, or removed. You can add your own attributes named in this way to
# indicate privacy if you wish, but in reality these can be modified like any other
# attribute.

# Start a new Python script by making features of the Bird class available
# that was created before
from Bird import *

# Next, create an instance of the class, then add a new attribute with an
# assigned value using dot notation
chick = Bird('Cheep, cheep!')
chick.age = '1 week'

# Now, display the values in both instance variable attributes
print('\nChick Says:',chick.talk())
print('Chick Age:',chick.age)

# Note: The attribute name specified to these built-in functions must be enclosed within
#       quotes.

# Then, modify the new attribute using dot notation and display its new
# value
chick.age = '2 weeks'
print('Chick Now:', chick.age)

# Next, modify the new attribute once more, this time using a built-in
# function
setattr(chick,'age','3 weeks')

# Now, display a list of all non-private instance attributes and their
# respective values using a built-in function
print('\nChick Attributes..')
for attrib in dir(chick): 
  if(attrib[0]!='_'):  
    print(attrib,':',getattr(chick,attrib))

# Finally, remove the new attribute and confirm its removal using a built-in
# function
delattr(chick,'age')
print('\nChick age Attribute?',hasattr(chick,'age'))

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to see the instance attributes get
# addressed

# > py .\address.py
# 
# Chick Says: Cheep, cheep!
# Chick Age: 1 week
# Chick Now: 2 weeks
# 
# Chick Attributes..
# age : 3 weeks
# count : 1
# sound : Cheep, cheep!
# talk : <bound method Bird.talk of <Bird.Bird object at 0x000001D7B13A0EF0>>
# 
# Chick age Attribute? False

# Note: This loop skips any attribute whose name begins with an underscore, so
#       “private” attributes will not get displayed in the list.

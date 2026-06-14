# Manipulating lists
#
# List variables, which can contain multiple items of data, are widely used in
# Python programming and have a number of “methods” that can be “dot-
# suffixed” to the list name for manipulation:
#
# List Method:                          Description:
# list.append(x)               Adds item x to the end of the list
# list.extend(L)               Adds all items in list L to the end of the list
# list.insert(i,x)             Inserts item x at index position i
# list.remove(x)               Removes first item x from the list
# list.pop(i)                  Removes item at index position i and returns it
# list.index(x)                Returns the index position in the list of first item x
# list.count(x)                Returns the number of times x appears in the list
# list.sort()                  Sort all list items, in place
# list.reverse()               Reverse all list items, in place
#
# Python also has a useful len(L) function that returns the length of the list L as the
# total number of elements it contains. Like the index() and count() methods, the
# returned value is numeric so cannot be directly concatenated to a text string for
# output.
#
# String representation of numeric values can, however, be produced by Python’s
# str(n) function for concatenation to other strings, which returns a string version of
# the numeric n value. Similarly, a string representation of an entire list can be
# returned by the str(L) function for concatenation to other strings. In both cases,
# remember that the original version remains unchanged as the returned versions
# are merely copies of the original version.
# 
# Individual list elements can be deleted by specifying their index number to the
# Python del(i) function. This can remove a single element at a specified i index
# position, or a “slice” of elements can be removed using slice notation i1:i2 to
# specify the index number of the first and last element. In this case, i1 is the index
# number of the first element to be removed and all elements up to, but not
# including, the element at the i2 index number will be removed.
# 
# Note: For lists that contain both numerical and string values, the sort() method returns
# the list elements sorted first numerically then alphabetically – for example as
# 1,2,3,A,B,C.
#
# Note: Python also has an int(s) function that returns a numeric version of the string s
# value.

# Start a new Python script by initializing two lists of three elements each
# containing string values
basket = ['Apple','Bun','Cola']
crate = ['Egg','Fig','Grape']

# Next, add statements to display the contents of the first list’s elements
# and its length
print('Basket List:', basket)
print('Basket Elements:',len(basket))

# Now, add statements to add an element and display all list elements, then
# remove the final element and display all list elements once more
basket.append('Damson')
print('Appended:', basket)
print('Last Item Removed:',basket.pop())
print('Basket List:', basket)
# Finally, add statements to add all elements of the second list to the first
# list and display all the first list elements, then remove elements and
# display the first list again
basket.extend(crate)
print('Extended:', basket)
del basket[1]
print('Item Removed:', basket)
del basket[1:3]
print('Slice Removed:', basket)

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to see the lists get manipulated

# Note: The last index number in the slice denotes at what point to stop removing
# elements, but the element at that position does not get removed.
# Restricting lists
#
# Tuple
# The values in a regular list can be changed as the program proceeds (they are
# “mutable”), but a list can be created with fixed “immutable” values that cannot
# be changed by the program.
# A restrictive immutable Python list is known as a “tuple” and is created by
# assigning values as a comma-separated list between parentheses in a process
# known as “tuple packing”:
#
# colors-tuple = ( ‘Red’ , ‘Green’ , ‘Red’ , ‘Blue’, ‘Red’ )
#
# An individual tuple element can be referenced using the tuple name followed by
# square brackets containing that element’s index number. Usefully, all values
# stored inside a tuple can be assigned to individual variables in a process known
# as “sequence unpacking”:
#
# a , b , c , d , e = colors-tuple
#
# Set
# The values in a regular list can be repeated in its elements, as in the tuple above,
# but a list of unique values can be created where duplication is not allowed. A
# restrictive Python list of unique values is known as a “set” and is created by
# assigning values as a comma-separated list between curly brackets (braces):
#
# phonetic-set = { ‘Alpha’ , ‘Bravo’ , ‘Charlie’ }
#
# Individual set elements cannot be referenced using the set name followed by
# square brackets containing an index number, but instead sets have methods that
# can be dot-suffixed to the set name for manipulation and comparison:
#
# Set Method:                          Description:
# set.add(x)                           Adds item x to the set 
# set.update(x,y,z)                    Adds multiple items to the set
# set.copy()                           Returns a copy of the set
# set.pop()                            Removes one random item from the set
# set.discard( x )                     Removes item x if found in the set
# set1.intersection(set2)              Returns items that appear in both sets
# set1.difference(set2)                Returns items in set1 but not in set2
#
# Note: Like index numbering with lists, the items in a tuple sequence are numbered
# from zero.
#
# Note: There must be the same number of variables as items to unpack a tuple.
#
# Note: More set methods can be found in the Python documentation.
#
# The Python type() function can be used to ascertain these lists’ data structure
# class, and the Python built-in membership operator in can be used to find values
# in a set.

# Start a new Python script by initializing a tuple then display its contents, length, and type
zoo = ('Kangaroo', 'Leopard', 'Moose')
print('Tuple:', zoo, '\tLength:', len(zoo))
print(type(zoo))

# Next, initialize a set and add another element, then display its contents, length, and type
bag = {'Red', 'Green', 'Blue'}
bag.add('Yellow')
print('\nSet:', bag, '\tLength', len(bag))
print(type(bag))

# Now, add statements to seek two values in the set
print('\nIs Green In bag Set?:', 'Green' in bag)
print('Is Orange In bag Set?:', 'Orange' in bag)

# Finally, initialize a second set and display its contents, length, and all common values found in both sets
box = {'Red', 'Purple', 'Yellow'}
print('\nSet:', box, '\tLength:', len(box))
print('Common To Both Sets:', bag.intersection(box))

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see the tuple and set values

# Note: A set may also be created by specifying the brace-enclosed list within the
# parentheses of a set() constructor and an immutable set can be created using a
# frozenset() constructor.
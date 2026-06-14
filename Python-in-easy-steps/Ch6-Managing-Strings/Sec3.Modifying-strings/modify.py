# Modifying strings
#
# The Python 'str' object has many useful methods that can be dot-suffixed to its
# name for modification of the string and to examine its contents. The most
# commonly used string modification methods are listed in the table below,
# together with a brief description:
#
#      Method:                                        Description:
#   capitalize( )                       Change string’s first letter to uppercase
#
#   title( )                            Change all first letters to uppercase
#
#   upper( )                            Change the case of all letters to uppercase,
#   lower( )                            to lowercase,
#   swapcase( )                         or to the inverse of the current case respectively
#
#   join( seq )                         Merge string into separator sequence seq
#
#   lstrip( )                           Remove leading whitespace, 
#   rstrip ( )                          trailing whitespace,
#   strip( )                            or both leading and trailing whitespace respectively
#   
#   replace( old , new )                Replace all occurrences of old with new
#
#   ljust( w , c )                      Pad string to right or left respectively to 
#   rjust( w , c )                      total column width w with character c
#
#   center( w , c )                     Pad string each side to total column width w with character c (default is space)
#
#   count( sub )                        Return the number of occurrences of sub
#
#   find( sub )                         Return the index number of the first occurrence of sub or return -1 if not found
#
#   startswith( sub )                   Return True if sub is found at start or 
#   endswith( sub )                     end respectively – otherwise return False
#
#   isalpha( )                          Return True if all characters are letters only,
#   isnumeric( )                        are numbers only, or are letters or numbers
#   isalnum( )                          only – otherwise return False
#
#   islower( )                          Return True if string characters are lowercase,
#   isupper( )                          uppercase, or all first letters are uppercase
#   istitle( )                          only – otherwise return False
#
#   isspace( )                          Return True if string contains only whitespace – otherwise return False
# 
#   isdigit( )                          Return True if string contains only digits or
#   isdecimal( )                        decimals – otherwise return False
#
#
# Note: A space character is not alphanumeric so isalnum() returns False when examining strings that contain spaces.

# A space character is not alphanumeric so isalnum() returns False when examining strings that contain spaces:
string = 'python in easy steps'

# Next, display the string capitalized, titled, and centered:
print('\nCapitalized:\t',string.capitalize())
print('\nTitled:\t\t',string.title())
print('\nCentered:\t',string.center(30,'*'))

# Now, display the string in all uppercase and merged with a sequence of two asterisks:
print('\nUppercase:\t',string.upper())
print('\nJoined:\t',string.join('**'))

# Then, display the string padded with asterisks on the left:
print('\nJustified:\t',string.rjust(30,'*'))

# Finally, display the string with all occurrences of the ‘s’ character replaced by asterisks:
print('\nReplaced:\t',string.replace('s','*'))

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see modified strings get displayed


# > py .\modify.py
#
# Capitalized:     Python in easy steps
#
# Titled:          Python In Easy Steps
#
# Centered:        *****python in easy steps*****
#
# Uppercase:       PYTHON IN EASY STEPS
#
# Joined:  *python in easy steps*
#
# Justified:       **********python in easy steps
#
# Replaced:        python in ea*y *tep*

# Note: With the rjust() method a RIGHT-justified string gets padding added to its LEFT, 
# and with the ljust() method a LEFT-justified string gets padding added to its RIGHT.
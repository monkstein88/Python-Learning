# Calculating decimals
# 
# Python programs that attempt floating-point arithmetic can produce unexpected
# and inaccurate results because the floating-point numbers cannot accurately
# represent all decimal numbers.

# Start a new Python script by initializing two variables with floating-point values
item = 0.70
rate = 1.05

# Next, initialize two more variables by attempting floating-point arithmetic with the first two variables
tax = item * rate 
total = item + tax 

# Now, add statements to display variable values formatted to have two decimal places so trailing zeros are shown
print('Item:\t','%.2f' % item)
print('Tax:\t','%.2f' % tax)
print('Total:\t','%.2f' % total)

# Save the file in your scripts directory, then open a Command Prompt window there and run the program – 
# to see the output display an inaccurate addition

# To help understand this problem, edit all three print statements to display the variable values expanded 
# to 20 decimal places, then run the modified program
print('Item:\t','%.20f' % item)
print('Tax:\t','%.20f' % tax)
print('Total:\t','%.20f' % total )

# # Here, the variable values are formatted using a string substitution technique to show two decimal places –
# # described in more detail (here- Ch6 Managing string).

# It is now clear that the tax value is represented numerically slightly below 0.735,
# so gets rounded down to 0.73. Conversely, the total value is represented
# numerically slightly above 1.435, so gets rounded up to 1.44, creating the
# apparent addition error.
#
# Errors in floating-point arithmetic can be avoided using Python’s “decimal”
# module. This provides a 'Decimal()' object with which floating-point numbers can
# be more accurately represented.

# Add a statement at the beginning of the program to import the “decimal” module to make all features available
from decimal import *

# Next, edit the first two variable assignment to objects
item = Decimal(0.70)
rate = Decimal(1.05)

# Next, initialize two more variables by attempting floating-point arithmetic with the first two variables
tax = item * rate 
total = item + tax 

# Now, add statements to display variable values formatted to have two decimal places so trailing zeros are shown
print('Item:\t','%.2f' % item)
print('Tax:\t','%.2f' % tax)
print('Total:\t','%.2f' % total)

# Save the changes, then run the modified program to see both tax and total representations will now get rounded down –
# so the output will show accurate addition when string formatting is changed back to two decimal places

# Note: This problem is not unique to Python – Java has a 'BigDecimal' class that overcomes this problem in much
# the same way as the decimal module in Python.

# Note: Always use the Decimal() object to calculate monetary values or anywhere that accuracy is essential.
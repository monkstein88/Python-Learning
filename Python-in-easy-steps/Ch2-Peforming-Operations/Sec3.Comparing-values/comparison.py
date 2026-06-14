# -*- coding: utf-8 -*-

# The operators that are commonly used in Python programming to compare two
# operand values are listed in the table below:
# Operator:      Comparative test:
#    ==              Equality
#    !=             Inequality
#    >             Greater than
#    <              Less than
#    >=          Greater than or equal to
#    <=          Less than or equal to
#
# The == equality operator compares two operands and will return True if both are
# equal in value, otherwise it will return a False value. If both are the same number
# they are equal, or if both are characters their ASCII code values are compared
# numerically to achieve the comparison result.
#
# Conversely, the != inequality operator returns True if two operands are not equal,
# using the same rules as the == equality operator, otherwise it returns False.
# Equality and inequality operators are useful in testing the state of two variables
# to perform conditional branching in a program according to the result.

# Note: A-Z uppercase characters have ASCII code values 65-90 and a-z lowercase characters 
# have ASCII code values 97-122.

# The > “greater than” operator compares two operands and will return True if the
# first is greater in value than the second, or it will return False if it is equal or less
# in value. The < “less than” operator makes the same comparison but returns True
# if the first operand is less in value than the second, otherwise it returns False. A >
# “greater than” or < “less than” operator is often used to test the value of an
# iteration counter in a loop.
#
# Adding the = operator after a > “greater than” or < “less than” operator makes it
# also return True if the two operands are exactly equal in value.


# initializing five variables with values for comparison
nil = 0
num = 0
max = 1
cap = 'A'
low = 'a'

# add statements to display the results of numeric and character
print('Equality:\t',nil,'==',num,nil == num)
print('Equality:\t',cap,'==',low,cap == low)

# add a statement to display the result of an inequality comparison
print('Inequality:\t',nil,'!=',max,nil != max)

# add statements to display the results of greater and lesser comparisons
print('Greater:\t',nil,'>',max,nil > max) 
print('Lesser:\t',nil,'<',max,nil < max)

# add statements to display the results of greater or equal and lesser or equal comparisons
print('More Or Equal:\t',nil,'>=',num,nil >= num)
print('Less or Equal:\t',max,'<=',num,max<=num)

# Note: The \t escape sequence shown here adds an invisible tab character to format the output.

# Note: The ASCII code value for uppercase “A” is 65, but for lowercase “a” it’s 97 – so their 
# comparison here returns False.


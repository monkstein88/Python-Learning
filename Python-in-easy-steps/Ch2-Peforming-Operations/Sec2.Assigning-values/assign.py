# -*- coding: utf-8 -*-

# The operators that are used in Python programming to assign values are listed in
# the table below. All except the simple = assignment operator are a shorthand
# form of a longer expression, so each equivalent is given for clarity:
#
# Operator:        Example:       Equivalent:
#    =              a = b           a = b
#   +=              a += b          a = ( a + b )
#   -=              a -= b          a = ( a - b )
#   *=              a *= b          a = ( a * b )
#   /=              a /= b          a = ( a / b )
#   %=              a %= b          a = ( a % b )
#  //=              a //= b         a = ( a // b )
#  **=              a **= b         a = ( a ** b )
#
# In the example above, the variable named “a” is assigned the value that is
# contained in the variable named “b” – so that becomes the new value stored in
# the a variable.
#
# It is important to regard the = operator to mean “assign” rather than “equals” to avoid confusion with the
# == equality operator.
#
# The += operator is useful to add a value onto an existing value that is stored in
# the a variable.
# In the table example, the += operator first adds the value contained in variable a
# to the value ontained in variable b. It then assigns the result to become the new
# value stored in variable a.
# All the other operators work in the same way by making the arithmetical
# operation between the two values first, then assigning the result of that operation
# to the first variable – to become its new stored value.
# With the %= operator, the first operand a is divided by the second operand b,
# then the remainder of that operation is assigned to the a variable.


# initializes two variables by assigning integer values and displays both assigned values
a = 8
b = 4 
print('Assign Values:\t\t','a=',a,'\tb=',b)
# add and assign a new value to the first variable and display its stored value
a += b
print('Add & Assign:\t\t','a=',a,'(8 + 4)') 
# subtract and assign a new value to the first variable and display its stored value, then multiply and assign a 
# value to the first variable and display its stored value
a -= b
print('Subtract & Assign:\t','a=',a,'(12-4)')

a *= b 
print('Multiply & Assign:\t','a=',a,'(8 x 4)')
# divide and assign a new value to the first variable and display its stored value, then modulo and assign a
# value to the first variable and display its stored value
a /= b 
print('Divide & Assign:\t','a=',a,'(32 ÷ 4)')

a %= b 
print('Modulo & Assign:\t','a=',a,'(8 % 4)')

# Note: Unlike the = assign operator, the == equality operator compares operands
# -*- coding: utf-8 -*-

# The arithmetical operators commonly used in Python programming are listed in
# the table below, together with the operation they perform:
#
# Operator:  Operation:
#    +       Addition
#    -      Subtraction
#    *     Multiplication
#    /        Division
#    %        Modulo 
#    //    Floor division
#    **      Exponent
#
# The operators for addition, subtraction, multiplication, and division act as you
# would expect. Care must be taken, however, to group expressions where more
# than one operator is used to clarify the expression – operations within innermost
# parentheses are performed first. For example, with this expression:
# a = b * c - d % e / f
# 
# Note: Values used with operators to form expressions are called “operands” – in the
# expression 2 + 3 the numerical values 2 and 3 are the operands.
#
# The desired order in which the operations should be performed is unclear but can
# be clarified by adding parentheses, like this:
# a = ( b * c ) - ( ( d % e ) / f )
#
# The % modulo operator will divide the first given number by the second given
# number and return the remainder of the operation. This is useful to determine if a
# number has an odd or even value.
# The // floor division operator performs just like the / division operator, but
# truncates the result at the decimal point – removing any floating point value.
# The ** exponent operator returns the result of the first operand raised to the
# power of the second operand.

#  initializing two variables with integer values
a = 8
b = 2 
# display the result of adding the variable values
print('Addition:\t',a,'+',b,'=',a+b)
# display the result of subtracting the variable values
print('Subtraction:\t',a,'-',b,'=',a-b)
# display the result of multiplying the variable values
print('Multiplication:\t',a,'*',b,'=',a*b)
# display the result of dividing the variable values both with...
print('Division:\t', a,'÷',b,'=', a/b)
# ... and without the floating-point value
print('Floor Division:\t', a,'÷',b,'=', a//b)
# display the remainder after dividing the values
print('Modulo:\t',a,'%',b,'=',a%b)
# display the result of raising the first operand to the power of the second operand
print('Exponent:\t',a,'² = ',a**b,sep='')

# Note: The \t escape sequence shown here adds an invisible tab character to format the output.
# Note: You can use the sep parameter to explicitly specify the separation between output – here it specifies no spaces 
#       by assigning two unspaced single quote marks.
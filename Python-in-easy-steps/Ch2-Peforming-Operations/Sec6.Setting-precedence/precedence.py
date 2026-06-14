# Setting precedence
#
# Operator precedence determines the order in which the Python interpreter
# evaluates expressions. For example, in the expression 3 * 8 + 4 the default order of
# precedence determines that multiplication is completed first, so the result is 28
# (24 + 4).
#
# Note: The * multiply operator is on a higher row than the + addition operator – so in the expression 3 * 8 + 4
# multiplication is completed first, before the addition.
# 
# The table below lists operator precedence in descending order – those on the
# middle row have highest precedence, those on lower rows have successively
# lower precedence. The precedence of operators on the same row is chained Left-To-Right:
#
# Operator:                                      Description:
#    **                                           Exponent
#    +                                            Positive
#    -                                            Negative
#    ~                                           Bitwise NOT
#    *                                          Multiplication
#    /                                            Division
#   //                                          Floor division
#    %                                             Modulo
#    +                                            Addition
#    -                                           Subtraction 
#    |                                            Bitwise OR
#    ^                                          Bitwise XOR
#    &                                          Bitwise AND
#    >>                                        Bitwise right shift
#    <<                                        Bitwise left shift
# >, >=, <, <=, ==, !=                           Comparison
# = , %= , /= , //= , -= , += , *= , **=         Assignment
# is , is not                                     Identity
# in , not in                                    Membership
# not                                             Boolean NOT
# and                                             Boolean AND
# or                                              Boolean OR
# 
# Note: The bitwise, identity, and membership operators are introduced later in this book – but are included here for
# completeness.

# Start a new Python script by initializing three variables with integer values for precedence comparison
a = 2
b = 4
c = 8
# Next, add statements to display the results of default precedence and forcing addition before multiplication
print('\nDefault Order:\t',a,'*',c,'+','=',a*c+b)
print('Forced Order:\t',a,'* (',c,'+',b,') =',a*(c+b))
# Now, add statements to display the results of default precedence and forcing subtraction before division
print('\nDefault Order:\t',c,'//',b,'-',a,'=',c//b-a)
print('Forced Order:\t',c,'// (',b,'-',a,') =',c//(b-a))
# Finally, add statements to display the results of default precedence and forcing addition before modulo operation and before exponent operation
print('\nDefault Order:\t',c,'%',a,'+',b,'=',c%a+b)
print('Forced Order:\t',c,'% (',a,'+',b,') =',c%(a+b))

print('\nDefault Order:\t',c,'**',a,'+',b,'=',c**a+b)
print('Forced Order:\t',c,'** (',a,'+',b,') =',c**(a+b))

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – to see the results of default and
# explicit precedence.

# Note: The // floor division operator truncates floating point values at the decimal point – but the / division operator retains them.

# Note: Do not rely upon default precedence – always use parentheses to clarify your expressions.
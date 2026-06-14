# Manipulating bits
#
# In computer terms, each byte comprises eight bits that can each contain a 1 or a 0
# to store a binary number, representing decimal values from 0 to 255. Each bit
# contributes a decimal component only when that bit contains a 1. Components
# are designated right-to-left from the “Least Significant Bit” (LSb) to the “Most
# Significant Bit” (MSb). The binary number in the bit pattern below is 00110010
# and represents the decimal number 50 (2+16+32):
#
# Bit No.   8    7    6    5    4    3    2    1   
#         (MSb)                               (LSb)
# Decimal  128   64   32   16   8    4    2    1
# Binary    0    0    1    1    0    0    1    0
#
# Note: Many Python programmers never use bitwise operators but it is useful to understand what they are and how
# they may be used.
#
# It is possible to manipulate individual parts of a byte using the Python “bitwise”
# operators listed and described below:
# 
# Operator:          Name:                 Binary number operation:
#    |                 OR                  Return a 1 in each bit where either of two compared bits is a 1. Example:1010 | 0101 = 1111
#    &                AND                  Return a 1 in each bit where both of two compared bits is a 1. Example: 1010 & 1100 = 1000
#    ~                NOT                  Return a 1 in each bit where neither of two compared bits is a 1. Example: 1010 ~ 0011 = 0100
#    ^                XOR                  Return a 1 in each bit where only one of two compared bits is a 1. Example: 1010 ^ 0100 = 1110
#   <<              Shift left             Move each bit that is a 1 a specified number of bits to the left. Example: 0010 << 2 = 1000
#   >>              Shift right            Move each bit that is a 1 a specified number of bits to the right. Example: 1000 >> 2 = 0010
#
# Note: Each half of a byte is known as a “nibble” (4 bits). The binary numbers in the examples in the table
# describe values stored in a nibble.
# 
# Unless programming for a device with limited resources there is seldom a need
# to utilize bitwise operators, but they can be useful. For instance, the XOR
# (eXclusive OR) operator lets you exchange values between two variables
# without the need for a third variable.
 
# Start a new Python script by initializing two variables with numeric values and display these initial values
a = 10
b = 5
print('a =',a,'\tb =', b)

# Next, add a statement to change the first variable’s decimal value by binary bit manipulation
# 1010 ^ 0101 = 1111 (decimal 15)
a = a ^ b

# Now, add a statement to change the second variable’s decimal value by binary bit manipulation
# 1111 ^ 0101 = 1010 (decimal 10)
b = a ^ b

# Then, add a statement to change the first variable’s decimal value once more by further bit manipulation
# 1111 ^ 1010 = 0101 (decimal 5)
a = a ^ b

# Finally, add a statement to display the exchanged values
print('a =', a,'\tb =', b)

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see the result of bitwise operations

# Note: Do not confuse bitwise operators with logical operators. Bitwise operators compare binary numbers,
# whereas logical operators evaluate Boolean values.
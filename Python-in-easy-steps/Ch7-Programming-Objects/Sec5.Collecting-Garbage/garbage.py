# Start another Python script by making features of the class file available
from Songbird import *

# Next, create an instance of the class, then display its instance attribute
# values and its identity address
bird_1 = Songbird('Koko','Tweet, tweet!\n')
print(bird_1.name,'ID:',id(bird_1))
bird_1.sing()

# Now, delete this instance – calling its destructor method
del bird_1

# Create two more instances of the class, then display their instance
# attribute values and their identity addresses
bird_2 = Songbird('Louie','Chirp, chirp!\n')
print(bird_2.name,'ID:',id(bird_2))
bird_2.sing()

bird_3 = Songbird('Misty','Squawk, squawk!\n')
print(bird_3.name,'ID:',id(bird_3))
bird_3.sing()

# Finally, delete these instances – calling their destructors
del bird_2
del bird_3

# Save the file in your scripts directory, then open a Command Prompt
# window there and run this program – to see memory space handled by
# garbage collection

# > py .\garbage.py
# Koko Is Born...
# Koko ID: 2176178494384   
# Koko Sings: Tweet, tweet!
#
# Koko Flew Away!
#
# Louie Is Born...
# Louie ID: 2176178494384
# Louie Sings: Chirp, chirp!
#
# Misty Is Born...
# Misty ID: 2176178494432
# Misty Sings: Squawk, squawk!
#
# Louie Flew Away!
#
# Misty Flew Away!


# Note: The second instance created here is allocated the memory address vacated when
#       the first instance was deleted.
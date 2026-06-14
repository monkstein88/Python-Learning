# Running a timer
# 
# Getting the current time both before and after an event means that the duration of
# the event can be calculated by their difference. The Python “time” module can
# be imported into a program to provide various time-related functions.
# 
# Current system time is usually counted as the number of seconds elapsed since
# the Epoch at 00:00:00 GMT on January 1, 1970. The 'time' module’s time() method
# returns the current time in seconds since the Epoch as a floating point number
# when called.
# 
# The figure returned by the 'time()' method can be converted into a “struct_time”
# object using 'gmtime()' or 'localtime()' methods. This object has attributes of 'tm_year',
# 'tm_mon', 'tm_mday', 'tm_hour', 'tm_ min', 'tm_sec', 'tm_wday', 'tm_yday', 'tm_yday' and 
# 'tm_isdst' that can be referenced using dot notation. For example, 'struct.tm_wday'.
# 
# All values in a 'struct_time' object are stored as numeric values but can be
# transformed into text equivalents using the 'strftime()' method. This requires an
# argument that is a format “directive” followed by the name of the 'struct_time'
# object. The possible directives include those listed in the table here for the
# datetime object. For example, strftime( ‘%A’ , struct ) for weekday.
# 
# Usefully, the time module also provides a sleep() method that can be used to pause
# execution of a program. Its argument specifies the amount of time in seconds by
# which to delay execution.

# Start a new Python script by importing the “time” module to make its features available
from time import *

# Next, initialize a variable with a floating point number that is the current elapsed time since the Epoch
start_timer = time()

# Now, add a statement to create a 'struct_time' object from the elapsed time value
struct = localtime(start_timer)

# Then, announce that a countdown timer is about to begin from the current time starting point
print('\nStarting Countdown At:',strftime('%X',struct))

# Note: The gmtime() method converts elapsed time from the Epoch to a struct_time object at UTC with the
# Daylight Saving Time always set to zero, whereas localtime() converts to a struct_time object at your local
# system time.

# Add a loop to initialize and print a counter variable value then decrement the counter by one and pause for one second on each iteration
i=10
while i > -1:
  print(i)
  i -= 1
  sleep(1)

# Next, initialize a variable with a floating point number that is the current elapsed time now since the Epoch
end_timer = time()

# Now, initialize a variable with the rounded seconds value of the time difference between the two timed points
difference = round(end_timer - start_timer)

# Finally, add a statement to display the time taken to execute the countdown loop
print('\nRuntime: ', difference, 'Seconds')

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see the loop pause on each iteration and elapsed time

# Python Console Output: #
 
# Starting Countdown At: 04:04:30
# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1
# 0
#
# Runtime:  11 Seconds

# Note: The argument to the sleep() method may be a floating point number to indicate a more precise sleep pause time.

# Note: Do not confuse the 'time.strftime()' method used in this example with the 'datetime.strftime()' method used
# in the previous example.
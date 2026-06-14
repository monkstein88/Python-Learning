# Telling the time
# 
# The Python “datetime” module can be imported into a program to make use of
# times and dates. It provides a 'datetime' object with attributes of 'year', 'month', 'day',
# 'hour', 'minute', 'second', 'microsecond'.
# 
# A 'datetime' object has a 'today()' method that assigns the current date and time values
# to its attributes and returns them in a tuple. It also has a 'getattr()' method that
# requires two arguments specifying the datetime object name and attribute to
# retrieve. Alternatively, the attributes can be referenced using dot notation such as
# 'datetime.year'.
# 
# All values in a 'datetime' object are stored as numeric values but can, usefully, be
# transformed into text equivalents using its 'strftime()' method. This requires a single
# string argument that is a “directive” specifying which part of the tuple to return
# and in what format. The possible directives are listed in the table below:
#
#   Directive:                               Returns:
#      %A                  Full weekday name (%a for abbreviated day name)
#      %B                  Full month name (%b for abbreviated month name)
#      %c                  Date and time appropriate for locale
#      %d                  Day of the month number 1-31
#      %f                  Microsecond number 0-999999
#      %H                  Hour number 0-23 (24-hour clock)
#      %I                  Hour number 1-12 (12-hour clock)
#      %j                  Day of the year number 0-366
#      %m                  Month number 1-12
#      %M                  Minute number 0-59
#      %p                  AM or PM equivalent for locale
#      %S                  Second number 0-59
#      %w                  Week day number 0(Sunday)-6
#      %W                  Week of the year number 0-53
#      %X                  Time appropriate for locale (%x for appropriate date)
#      %Y                  Year 0001-9999 (%y for year 00-99)
#      %z                  Timezone offset from UTC as +HHMM or -HHMM
#      %Z                  Timezone name
# 
# Note: As the datetime object is in a module of the same name, simply importing the module means it would be
# referenced as 'datetime.datetime'. Use 'from datetime import *' so it can be referenced just as datetime.
#
# Note: As the 'strftime()' method requires a string argument, the directive must be enclosed between quote marks.


# Start a new Python script by importing the “datetime” module to make its features available
from datetime import *

# Next, create a datetime object with attributes assigned to current date and time values then display its contents
today = datetime.today()
print('Today Is:', today)

# Add a loop to display each attribute value individually
for attr in \
['year','month','day','hour','minute','second','microsecond']:
  print(attr,':\t',getattr(today,attr))

# Now, add a statement to display time using dot notation
print('Time:',today.hour,':',today.minute,sep='')

# Then, assign formatted day and month names to variables
day = today.strftime('%A')
month = today.strftime('%B')

# Finally, add a statement to display the formatted date
print('Date:',day,month,today.day)

# Save the file in your scripts directory, then open a Command Prompt window there and run this program –
# to see the date and time values get displayed
#
# Note: Notice how the \ backslash character is used in this loop to allow a statement to continue 
# on the next line without causing an error.
#
# Note: You can assign new values to attributes of a datetime object using its 'replace()'
# method, such as 'today = today.replace(year=2020)'.
# Handling values
# 
# Values can be passed to a Python script on the web server when the browser
# makes an HTTP request. Those values can be used in the script and echoed in a
# response returned to the browser.
# 
# Python’s “cgi” module can be used to easily handle data passed from the web
# browser by an HTTP request. This provides a FieldStorage() constructor that
# creates an object storing the passed data as a dictionary of key:value pairs. Any
# individual value can then be retrieved by specifying its associated key name
# within the parentheses of that FieldStorage object’s getvalue() method.
# 
# The browser can submit data to the script using a “GET” method that simply
# appends key=value pairs to the script’s URL address. These follow a ? question
# mark character after the file name and multiple pairs must be separated by an &
# ampersand character.
# 
# For example, script.py?key1=value1&key2=value2.
# 
# <!-- Create a new HTML document containing hyperlinks with appended values to pass to a Python script -->
# <!DOCTYPE HTML>
# <html lang="en">
#     <head>
#         <meta charset="UTF-8">
#         <title>Python Appended Values</title>
#     </head>
#     <body>
#         <h1>
#             <a href="get.py?make=Ferrari&model=Dino">Ferrari</a>
#             <a href="get.py?make=Fiat&model=Topolino">Fiat</a>
#             <a href="get.py?make=Ford&model=Mustang">Ford</a>
#         </h1>
#     </body>
# </html>
#
# 

# Next, start a new Python script by making CGI handling features
# available and create a FieldStorage data object
import cgi 

data = cgi.FieldStorage()

# Now, assign two passed values to variables by specifying their associated
# key names
make = data.getvalue('make')
model = data.getvalue('model')

# Then, add statements to output an entire HTML web page including
# passed values in the output
print('Content-type:text/html;\r\n\r\n')
print('<!DOCTYPE HTML>')
print('<html lang="en">')
print('<head>')
print('<meta charset="UTF-8">')
print('<title>Python Response</title>')
print('</head>')
print('<body>')
print('<h1>',make,model,'</h1>')
print('<a href="get.html">Back</a>')
print('</body>')
print('</html>')

# Finally, save both files in the web server’s /htdocs directory

# Open a web browser and load the HTML document, then click any
# hyperlink – to see passed values in the response

# Note: The request string in the GET method is limited to 1024 characters so is
#       unsuitable for passing lots of key=value pairs.

# Note: The values appended to the URL are visible in the browser address field of the
#       response, so the GET method should not be used to send passwords or other
#       sensitive data values to the web server.
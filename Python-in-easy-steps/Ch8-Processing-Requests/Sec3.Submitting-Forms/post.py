# <!-- Submitting forms

# Passing data from a web page to a web server using the GET method to append
# key:value pairs to a URL is simple, but has some limitations – the request string
# length cannot exceed 1024 characters, and the values appear in the browser
# address field.

# As a more reliable alternative, the browser can submit data to the script using a
# “POST” method that sends the information to the web server as a separate
# message not appended to the URL.

# Python’s “cgi” module can be used to handle form data sent from the browser
# with the POST method in exactly the same way as data passed from the browser
# with the GET method. This module’s FieldStorage() constructor can create an
# object to store the posted data as a dictionary of key:value pairs for each form
# field. Any individual value can be retrieved by specifying its associated key
# name to the object’s getvalue() method. -->

# <!-- Create a new HTML document containing a form with two text fields containing default 
# values and a submit button to post all form values to a Python script -->
# <!DOCTYPE HTML>
# <html lang="en">
#     <head>
#         <meta charset="UTF-8">
#         <title>Python Form Values</title>
#     </head>
#     <body>
#         <form method="POST" action="post.py">
#             Make: <input type="text" name="make" value="Ford"> Model: <input type="text" name="model" value="Mustang">
#             <p><input type="submit" value="Submit"></p>
#         </form>
#     </body>
# </html>

# Next, start a new Python script by making CGI handling features available and create a FieldStorage data object
import cgi 

data = cgi.FieldStorage()

# Now, assign two passed values to variables by specifying their associated key names
make = data.getvalue('make')
model = data.getvalue('model')

# Then, add statements to output an entire HTML web page including posted values in the output
print('Content-type:text/html\r\n\r\n')
print('<!DOCTYPE HTML>')
print('<html lang="en">')
print('<head>')
print('<meta charset="UTF-8">')
print('<title>Python Response</title>')
print('</head>')
print('<body>')
print('<h1>',make,model,'</h1>')
print('<a href="post.html">Back</a>')
print('</body>')
print('</html>')

# Finally, save both files in the web server’s /htdocs directory

# Open a web browser and load the HTML document, then push the button – 
# to see posted values in the response

# Note: All the HTML documents in this chapter must be loaded into the browser via a
# web server domain such as localhost – you cannot simply open them directly to
# try these examples.

# Note: Click the Back hyperlink and change the text field values then submit the form
# again to see your new values echoed.
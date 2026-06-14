# <!-- Selecting options

# An HTML form can provide a drop-down list of possible options from which the
# user can select a single option to include its associated data for submission to the
# web server. The submitted value can then be retrieved by specifying its
# associated list key name within the parentheses of that FieldStorage object’s
# getvalue() method.

# Create a new HTML document containing a form with a drop-down
# options list and a submit button -->
# <!DOCTYPE HTML>
# <html lang="en">
#     <head> 
#         <meta charset="UTF-8"> 
#         <title>Selection List Example</title>
#     </head>
#         <body>
#             <form method="POST" action="selection.py">
#                 <select name="CityList">
#                     <option value="New York">New York</option>
#                     <option value="London">London</option>
#                     <option value="Paris">Paris</option>
#                     <option value="Beijing">Beijing</option>
#                 </select>
#                 <input type="submit" value="Submit">
#             </form>
#         </body>
# </html>
 
# Next, start a new Python script by making CGI handling features
# available and create a FieldStorage data object
import cgi
data = cgi.FieldStorage()

# Now, assign the selected option value to a variable
city = data.getvalue('CityList')

# Then, add statements to output an entire HTML web page including the
# posted option value in the output
print('Content-type:text/html\r\n\r\n')
print('<!DOCTYPE HTML>')
print('<html lang="en">')
print('<head><meta charset="UTF-8">')
print('<title>Python Response</title></head>')
print('<body>')
print('<h1>City:',city,'</h1>')
print('<a href="selection.html">Back</a>')
print('</body>')
print('</html>')

# Finally, save both files in the web server’s /htdocs directory and load the
# HTML document in a browser, then push the submit button – to see the
# selected value in the response

# Note: Typically, the first list option will be selected for submission by default, unless
#       you click open the drop-down list and select an alternative.

# Note: You can include the 'selected' attribute in an '<option>' tag to automatically select
#       one option in each list – to include a default choice.
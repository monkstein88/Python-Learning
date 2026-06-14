# Sending responses
# 
# Whenever a user asks to view an online web page in their browser it requests the
# page from the web server, and receives the page in response, via the HTTP
# protocol.
# 
# Where a requested web page address is an HTML document (typically with an
# .html file extension), the web server response will return that file to the browser
# so its contents can be displayed.
# 
# Where Python is installed on the computer hosting the web server, the web
# server can be configured to recognize Python scripts (typically with a .py file
# extension) and call upon the Python interpreter to process script code before
# sending an HTML response to the web server, for return to the browser client.
#
# A Python script requested by a web browser can generate a complete HTML
# document response by describing the content type on the first line as 'Content-
# type:text/html\r\n\r\n' so the web browser will parse the markup content for display
# on the screen.
#
# The examples in this chapter use the free Abyss Personal Edition web server
# available at www.aprelium.com Installed locally on your computer this can be
# addressed by the domain name localhost or by the IP address 127.0.0.1.
#

# Ensure the web server is running and configured to execute Python
# scripts

# Next, start a new Python script by describing its generated output content
# type to be an HTML document
print('Content-type:text/html\r\n\r\n')

# Now, add statements to output an entire web page including all its HTML
# markup tags
print('<!DOCTYPE_HTML>')
print('<html lang="en">')
print('<head>')
print('<meta charset="UTF-8">')
print('<title>Python Response</title>')
print('</head>')
print('<body>')
print('<hl>Hello From Python Online!</hl>')
print('</body>')
print('</html>')

# Finally, save the file in the web server’s HTML documents directory –
# typically this will be /htdocs

# Open a web browser and request the script from the web server via the
# HTTP protocol – to see the HTML document response provided by the
# Python script

# Note: The Content-type output description gets sent as an HTTP Header to the
#       browser, and must appear on the first line.

# Note: Enclose HTML attribute values within double quote marks so they do not get
#       confused with the single quote marks enclosing the strings.
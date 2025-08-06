import urllib.request

url = "http://www.nostarch.com"

# Set up headers (like a User-Agent)
headers = {}
headers['User-Agent'] = "Googlebot"

# Create a request object
request = urllib.request.Request(url, headers=headers)

# Open the URL
response = urllib.request.urlopen(request)

# Read and print the response
print(response.read().decode('utf-8'))

# Close the response
response.close()

import http.cookiejar
import urllib.request
from html.parser import HTMLParser

# 1. CookieJar - add_cookie_header
def add_cookie_header_example():
    cookie_jar = http.cookiejar.CookieJar()
    cookie_jar.set_cookie(http.cookiejar.Cookie(0, 'test', 'value', None, False, 'example.com', None, None, None, None, None, False, None, None, None))
    request = urllib.request.Request('http://example.com')
    cookie_jar.add_cookie_header(request)
    print(request.headers)

# 2. CookieJar - extract_cookies
def extract_cookies_example():
    cookie_jar = http.cookiejar.CookieJar()
    response = urllib.request.urlopen('http://example.com')
    cookie_jar.extract_cookies(response, urllib.request.Request('http://example.com'))
    for cookie in cookie_jar:
        print(cookie.name, cookie.value)

# 3. CookieJar - set_cookie
def set_cookie_example():
    cookie_jar = http.cookiejar.CookieJar()
    cookie_jar.set_cookie(http.cookiejar.Cookie(0, 'user', 'john', None, False, 'example.com', None, None, None, None, None, False, None, None, None))
    print("Cookies in jar:", cookie_jar)

# 4. HTMLParser - handle_starttag
class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(f"Start tag: {tag}")
        for attr in attrs:
            print(f"    {attr}")

def handle_starttag_example():
    parser = MyHTMLParser()
    html_data = "<html><body><h1>Title</h1></body></html>"
    parser.feed(html_data)

# 5. HTMLParser - handle_data
class MyHTMLParser(HTMLParser):
    def handle_data(self, data):
        print(f"Data: {data}")

def handle_data_example():
    parser = MyHTMLParser()
    html_data = "<html><body><h1>Title</h1><p>Some paragraph text</p></body></html>"
    parser.feed(html_data)

# Running the examples
if __name__ == "__main__":
    print("1. add_cookie_header Example")
    add_cookie_header_example()
    
    print("\n2. extract_cookies Example")
    extract_cookies_example()
    
    print("\n3. set_cookie Example")
    set_cookie_example()
    
    print("\n4. handle_starttag Example")
    handle_starttag_example()
    
    print("\n5. handle_data Example")
    handle_data_example()

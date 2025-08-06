import urllib.request
import queue
import threading 
import os

# Number of threads
threads = 10

# Target website and local directory
target = "http://www.blackhatpython.com"
directory = "/Users/justin/Downloads/joomla-3.1.1"

# File extensions to ignore
filters = [".jpg", ".gif", ".png", ".css"]  # Fixed missing dot in ".png"

# Change the current working directory
os.chdir(directory)

# Create a queue to store file paths
webpaths = queue.Queue()

# Walk through the directory and filter files
for root, dirs, files in os.walk("."):
    for file in files:
        remote_path = f"{root}/{file}"
        
        # Remove leading dot from relative paths
        if remote_path.startswith('.'):
            remote_path = remote_path[1:]
        
        # Add only files that do not have a filtered extension
        if os.path.splitext(file)[1] not in filters:
            webpaths.put(remote_path)

# Function to test remote URLs
def test_remote():
    while not webpaths.empty():
        path = webpaths.get()
        url = f"{target}{path}"
        request = urllib.request.Request(url=url)
        
        try:
            response = urllib.request.urlopen(request)
            content = response.read()
            
            print(f"[{response.code}] => {path}")
            response.close()
        
        except urllib.request.HTTPError as e:  # Fixed exception handling
            print(f"[*] Failed ({e.code}): {url}")

# Create threads and start them
threads_list = []
for i in range(threads):
    print(f"Spawning thread: {i}")
    t = threading.Thread(target=test_remote)
    t.start()
    threads_list.append(t)

# Wait for all threads to finish
for t in threads_list:
    t.join()

import os

path = os.path.join("/home/user", "project", "main.py")
print(path)

''' 
    expacted output
        [*] /home/user/project/main.py
'''

print(os.path.abspath("main.py"))

''' 
    expacted output
        [*] /home/user/project/main.py
'''

print(os.path.basename("/home/user/project/main.py"))


'''  
Extracting Filename
    expacted output
        [*] main.py

'''

print(os.path.dirname("/home/user/project/main.py"))

'''  
Extracting Directory
    expacted output
        [*] /home/user/project


'''

print(os.path.exists("/home/user/project/main.py"))

'''  
Extracting Directory
    expacted output
        [*] True

'''

print(os.path.isfile("/home/user/project/main.py"))

#true
print(os.path.isdir("/home/user/project"))


print(os.path.split("/home/user/project/main.py"))

'''
('/home/user/project', 'main.py')
8. Splitting Path into Directory and Filename (os.path.split)
'''

print(os.path.splitext("/home/user/project/main.py"))

'''
8. Splitting Path into Directory and Filename (os.path.split)
'''
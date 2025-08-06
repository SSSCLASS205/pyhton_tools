from optparse import *


parser=OptionParser("""
optparse.py [option]       
-------------------------------->
-n / --name :: yourname
-a / --age :: yourage

ex:
python optparse.py -n [name] -a [age]

""")

parser.add_option("-n","--name",dest="uname",type="string")
parser.add_option("-a","--age",dest="uage",type="string")

option,args=parser.parse_args()

if option.uname == None or option.uage==None:
    print(parser.usage)

else :
    name=str(option.uname)
    age=str(option.uage)
    print(name,age)
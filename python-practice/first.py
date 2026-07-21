import sys
mylist = []
count  = sys.getrefcount(mylist)                     
print("Number: ",count)
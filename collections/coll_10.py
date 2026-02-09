def numlist():
 numlist=[]
 for i in range(0,5):
  num=int(input("Enter a number :"))
  numlist.append(num)
 return tuple(numlist)
numtuple=numlist()
print(numtuple)
print(type(numtuple))
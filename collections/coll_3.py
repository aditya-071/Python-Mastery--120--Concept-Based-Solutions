# Write a python program to create a list of ten numbers by taking input from user named AR.
# Now copy even numbers in list EAR and odd numbers in list OAR.
 #Now display elements of EAR and OAR
AR=[]
for i in range(10):
 num=int(input("Enter the numbers :"))
 AR.append(num)
EAR=[]
OAR=[]
for num in AR:
 if num%2==0:
  EAR.append(num)
 else:
  OAR.append(num)
print("even numbers=",EAR)
print("odd numbers=", OAR)
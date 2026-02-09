#Write a python program to create a list of ten numbers by taking input from user. 
#Now check a number is presented in list or not.
numbers=[]
for i in range (10):
 num=int(input("Enter the numbers :"))
 numbers.append(num)
check_number=int(input("Enter the number to check :"))
if check_number in numbers:
 print("Number is presented in the list ")
else:
 print("Number is not presented in the list ")
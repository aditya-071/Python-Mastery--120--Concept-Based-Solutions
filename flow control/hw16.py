#Write a python program to find factorial of given number.
fact=int(input("enter the desired number you want factorial of: "))
i=1
while (i<fact) :
 fact=fact*i
 i=i+1
print("factorial",fact)
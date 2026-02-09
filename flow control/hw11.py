#Write a python program to find roots of quadratic equation ax2+bx+c=0.

import math
print("suppose your equation is in the form of: a*x*x+b*x+c=0 ")
a=eval(input("enter the value of a: "))
b=eval(input("enter the value of b: "))
c=eval(input("enter the value of c: "))
root1=(-b+math.sqrt(b*b-4*a*c))/(2*a)
root2=(-b-math.sqrt(b*b-4*a*c))/(2*a)
print(root1,"is first root.")
print(root2,"is second root.")
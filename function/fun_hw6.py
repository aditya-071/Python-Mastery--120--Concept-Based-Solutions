#factorial using recursion
def fact(n):
 if n==0 or n==1:
  return 1
 else:
  return n*fact(n-1)
x=int(input("enter the number you want to print factorial of: "))
f=fact(x)
print("factorial of",x,"is",f)
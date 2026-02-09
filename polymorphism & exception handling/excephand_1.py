#wap to find division of two numbers
try:
 x=int(input("enter first number: "))
 y=int(input("enter second number: "))
 z=x/y
 print("result: ",z)

except ValueError:
 print("enter numbers only")
except ZeroDivisionError:
 print("are you trying to divide by zero?")

finally:
 print("this is finally block.")
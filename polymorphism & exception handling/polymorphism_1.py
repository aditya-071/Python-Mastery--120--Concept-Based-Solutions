#polymorphism (method overloading)
class shape:
 def area(self,a=None,b=None): #default parameter
  if a is not None and b is None:
   print("area of square =",a**2)
  elif a is not None and b is not None:
   print("area of rectangle =",a*b)

sh=shape()
sh.area(2)
sh.area(2,4)
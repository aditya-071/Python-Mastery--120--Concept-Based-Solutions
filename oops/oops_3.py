#CINSTRUCTOR
class rectangle:
 def __init__(self,length,breadth):
  self.length=length
  self.breadth=breadth
 def area(self):
   return self.length*self.breadth
l=int(input("Enter length:"))
b=int(input("Rnter breadth:"))
rect=rectangle(l,b)
print("area =",rect.area())
 
  
  
 
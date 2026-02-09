#Write a python program to create a class named Shape. In Shape class create a 
#method named setValue(), this method initialize side of shape. By inheriting Shape 
#class create a new class Square. In Square class create a method area(), this method 
#return area of square. Now by inheriting Shape class create a new class Cube. In 
#Cube class create a method volume(), this method return volume of cube. Now Test 
#Square and Cube classes.

class shape:
	def setvalue(self,side):
		self.side=side
class square(shape):
	def area(self):
		return self.side*self.side
class cube(shape):
	def volume(self):
		return self.side*self.side*self.side
sq=square()
sq.setvalue(5)
print("area of square =",sq.area())
cu=cube()
cu.setvalue(5)
print("volume of cube =",cu.volume())


		

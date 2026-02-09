#wap to find volume and surface area of cuboid
l=eval(input("enter the length of cuboid"))
b=eval(input("enter the breadth of cuboid "))
h=eval(input("enter the height of cuboid "))
v=l*b*h
sa=2*(l*b+b*h+h*l)
print("volume of cuboid= ",v)
print("surface area of cuboid= ",sa)
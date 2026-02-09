#determine the quadrant from coordinates
x=eval(input("enter the coordinate at x axis: "))
y=eval(input("enter the coordinates at y axis: "))
if x>0 and y>0 :
 print("this point lies in first quadrant.")
elif x>0 and y<0 :
 print("this point lies in second quadrant.")
elif x<0 and y<0 :
 print("this point lies in third quadrant.")
else:
 print("this is in 4th quadrant.")
def area(x,y):
    return(x*y)
def peri(x,y):
    return(2*(x+y))
a=int(input("enter l: "))
b=int(input("enter b: "))
c=area(a,b)
d=peri(a,b)
print("area of rect",c)
print("peri of rect",d)
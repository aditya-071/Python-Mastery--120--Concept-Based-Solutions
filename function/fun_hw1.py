def area(length, breadth):
    return length * breadth

def peri(length, breadth):
    return 2 * (length + breadth)
length = float(input("Enter the length of the rectangle: "))
breadth = float(input("Enter the breadth of the rectangle: "))
print("Area of rectangle:", area(length, breadth))
print("Perimeter of rectangle:", peri(length, breadth))

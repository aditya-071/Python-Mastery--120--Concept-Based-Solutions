a=[]
for i in range(10):
 num=float(input("Enter the numbers :"))
 a.append(num)
add=sum(a)
avg=add/len(a)
print("addition of numbers=",add)
print("average of numbers= ",avg)
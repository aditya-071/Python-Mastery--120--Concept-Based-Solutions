#Write a python program to create a list of five students by taking input from user. 
#NOw display name of students in ascending and descending order. 

#students=[]
#for i in range(5):
 #names=input("Enter all the names :")
 #students.append(names)
#print("names in ascending order :")
#for name in sorted(students):
 #print (names)
#print("Names in descending order :")
#for name in sorted(students, reverse=True):
 #print (names)





students = []

for i in range(5):
    name = input(f"Enter name of student : ")
    students.append(name)

print("Students in Ascending Order (A–Z):")
for name in sorted(students):
    print(name)

print("Students in Descending Order (Z–A):")
for name in sorted(students, reverse=True):
    print(name)

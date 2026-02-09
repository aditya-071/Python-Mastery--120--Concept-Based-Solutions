name= input("enter your full name: ")
fullname = name.split()
short_name  = ""

for word in fullname[:-1]:
	short_name=short_name + word[0].upper() +"."
short_name=short_name + fullname[-1]

print(short_name)
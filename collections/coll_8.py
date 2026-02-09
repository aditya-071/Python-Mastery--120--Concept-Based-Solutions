dict1={}
for i in range(0,5):
	k=input("Enter key :")
	v=input("Enter value :")

	dict1[k]=v
print(dict1)
for k,v in dict1.items():
	print('k'"=" ,v)
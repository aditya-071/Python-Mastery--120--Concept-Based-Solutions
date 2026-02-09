#3. Write a program in python to search a substring in given string. 
string = input("Enter the main string: ")
substr = input("Enter the substring to search: ")
if substr in string:
    print("The substring  is present in the main string.")
else:
    print("The substring is not present in the main string.")

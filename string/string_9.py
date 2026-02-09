string = input("Enter an alphanumeric string: ")
digitcount = 0
for char in string:
    if char.isdigit():
        digitcount += 1
print("Number of digits in the given string:", digitcount)

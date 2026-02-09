def search(num_list, target):
    if target in num_list:
        return num_list.index(target)
    else:
        return False
numbers = [23, 45, 12, 89, 5, 78, 66, 10, 33, 55]
print("numbers in the list are: ",numbers)
search_number=eval(input("enter the number you want to search in: "))

result = search(numbers, search_number)

if result is not False:
    print(f"Number {search_number} found at index {result}.")
else:
    print(f"Number {search_number} not found in the list.")
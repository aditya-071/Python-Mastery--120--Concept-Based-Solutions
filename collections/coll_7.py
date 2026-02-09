# Program to create a set of ten numbers and traverse its elements
numbers = set()
print("Enter 10 numbers:")
while len(numbers) < 10:
    num = int(input(f"Enter number {len(numbers)+1}: "))
    numbers.add(num)  
print("The set elements are:")
for n in numbers:
    print(n)

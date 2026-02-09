def calc(a, b):
    summation = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b
    
    return [summation, subtraction, multiplication, division]
num1 =int(input("enter the first number: "))
num2 =int(input("enter the second number: "))

result = calc(num1, num2)
print(f"Results for numbers {num1} and {num2}:")
print(f"Sum: {result[0]}")
print(f"Subtraction: {result[1]}")
print(f"Multiplication: {result[2]}")
print(f"Division: {result[3]}")
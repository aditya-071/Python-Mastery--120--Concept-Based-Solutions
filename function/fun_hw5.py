def rev(input_string):
    return input_string[::-1]
text = input("enter the text you want to reverse: ")
reversed_text = rev(text)

print(f"Original String: {text}")
print(f"Reversed String: {reversed_text}")
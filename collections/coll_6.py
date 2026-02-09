#Write a python program to find number of occurrences of each vowel present in the 
# given string? 


string = input("Enter a string: ")
vowel = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
string = string.lower()
for char in string:
    if char in vowel:
        vowel[char] += 1
print("Vowel occurrences:")
for vowel, count in vowel.items():
    print(f"{vowel}: {count}")

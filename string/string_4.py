#Write a program in python to take a sentence as input. Now count words in given 
#sentence.

sen=input("Enter a sentence")
words=sen.split()
word_count = len(words)
print(len(words))
print("words are",len(words))




sentence = input("Enter a sentence: ")

words = sentence.split()

word_count = len(words)

print(f"Total number of words in the given sentence: {word_count}")

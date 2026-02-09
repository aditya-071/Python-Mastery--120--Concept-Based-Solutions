#Write a program in python to take a sentence as input. Now count occurrence of 
#‘The’ word in given sentence.

"""sen=input("Enter the sentence :")
word=sen.split()
count=word.count(the)
print("count occurrence of The word in given sentence :",count)"""





































sentence = input("Enter a sentence: ")
sentence_lower = sentence.lower()
words = sentence_lower.split()
count = words.count('the')

print("'The' occurs times in the given sentence.",count)


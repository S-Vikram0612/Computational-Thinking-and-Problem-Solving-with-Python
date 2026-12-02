'''
Write a Python program to read a sentence and find:
• Number of words
• Longest word in the sentence
Use appropriate built-in string methods.
'''

words = input("Enter a sentence: ").split()
print("Number of words:", len(words))
print("Longest word:", max(words, key=len) if words else "")

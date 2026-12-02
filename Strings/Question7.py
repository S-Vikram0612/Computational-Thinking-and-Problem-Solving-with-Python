'''
Write a Python program to read a sentence and find:
• Number of words
• Longest word in the sentence
Use appropriate built-in string methods.
'''

sentence = input("Enter a sentence: ")
words = sentence.split()
word_count = len(words)
longest_word = ""
for word in words:
    if len(word) > len(longest_word):
            longest_word = word
print("Number of words =", word_count)
print("Longest word =", longest_word)

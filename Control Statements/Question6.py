'''
Write a program that reads a sentence from the user and counts how many vowel it contains.
'''

sentence = input("Enter a sentence: ")
vowel_count = 0
for character in sentence.lower():
    if character in "aeiou":
            vowel_count += 1
print("Number of vowels =", vowel_count)

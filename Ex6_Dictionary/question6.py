'''
An online shopping website wants to identify frequently occurring words in customer reviews.
review = "good product good quality excellent product good quality"
a) Count the frequency of each word.
b) Treat uppercase and lowercase versions of a word as the same.
c) Display only the words occurring more than once.
'''

review = "good product good quality excellent product good quality"
frequencies = {}
for word in review.lower().split():
    frequencies[word] = frequencies.get(word, 0) + 1
repeated = {word: count for word, count in frequencies.items() if count > 1}
print("All frequencies:", frequencies)
print("Words occurring more than once:", repeated)

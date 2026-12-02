'''
Define a function display_words() that reads ebook.txt and returns a list of words containing
fewer than four characters.
'''

def display_words():
    fh = open("ebook.txt", "r")
    words = fh.read().split()
    fh.close()
    short_words = []
    for word in words:
            word = word.strip()
            if len(word) < 4:
                    short_words.append(word)
    return short_words
print(display_words())

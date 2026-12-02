'''
Define a function Find_all() that accepts a filename and returns a dictionary containing the
frequency of each word in the file.
'''

def Find_all(filename):
    fh = open(filename, "r")
    lines = fh.readlines()
    fh.close()
    frequency = {}
    for line in lines:
            words = line.split()
            for word in words:
                    word = word.strip().lower()
                    if word != "":
                            if word in frequency:
                                    frequency[word] = frequency[word] + 1
                            else:
                                    frequency[word] = 1
    return frequency
print(Find_all("ebook.txt"))

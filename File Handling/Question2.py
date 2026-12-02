'''
Define a function assignment_analyser() that accepts a filename and returns the total number of
characters, words, and lines in assignment.txt.
'''

def assignment_analyser(filename):
    fh = open(filename, "r")
    lines = fh.readlines()
    fh.close()
    character_count = 0
    word_count = 0
    for line in lines:
            character_count = character_count + len(line)
            words = line.split()
            for word in words:
                    word_count = word_count + 1
    line_count = len(lines)
    return character_count, word_count, line_count
characters, words, lines = assignment_analyser("assignment.txt")
print("Characters:", characters)
print("Words:", words)
print("Lines:", lines)

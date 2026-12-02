'''
Define a function sort_studentname() that reads student names from student.txt, sorts them
alphabetically, and writes the sorted names to sortstudent.txt.
'''

def sort_studentname():
    fh = open("student.txt", "r")
    names = fh.readlines()
    fh.close()
    names.sort()
    fh = open("sortstudent.txt", "w")
    fh.writelines(names)
    fh.close()
sort_studentname()
print("Sorted names written to sortstudent.txt")

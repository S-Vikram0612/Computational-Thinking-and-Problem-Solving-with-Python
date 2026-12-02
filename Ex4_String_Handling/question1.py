'''
Determine the output of the following Python string operations: MyString = "Data Science 2026"
a) print(MyString[0:4])
b) print(MyString[len(MyString)-1])
c) print(MyString[-6:-1])
d) print(2 * MyString)
e) print(MyString[::-2])
f) print(MyString[:4] + MyString[4:])
g) print(MyString.swapcase())
i) print(MyString.endswith("2026"))
j) print(MyString.upper())
k) print(MyString.lower())
l) print(MyString.count("a"))
m) print(MyString.find("Science"))
n) print(MyString.index("Data"))
o) print(MyString.replace("Science", "Analytics"))
p) print(MyString.split(" "))
q) print(MyString.isalpha())
r) print("2026".isdigit())
s) print("Data2026".isalnum())
'''

s = "Data Science 2026"
print(s[0:4]); print(s[len(s)-1]); print(s[-6:-1]); print(2 * s); print(s[::-2]); print(s[:4] + s[4:]); print(s.swapcase()); print(s.startswith("Data")); print(s.endswith("2026")); print(s.upper()); print(s.lower()); print(s.count("a")); print(s.find("Science")); print(s.index("Data")); print(s.replace("Science", "Analytics")); print(s.split(" ")); print(s.isalpha()); print("2026".isdigit()); print("Data2026".isalnum())

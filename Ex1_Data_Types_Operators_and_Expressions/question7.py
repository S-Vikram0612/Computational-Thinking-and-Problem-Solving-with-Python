'''
A digital electronics lab is teaching students how permission flags are stored and combined at the
bit level in operating systems. Each permission (Read, Write, Execute) is represented as a bit, and
two permission sets are given as integers a = 22 and b = 13. Develop a program to compute the
AND, OR, XOR, NOT, left shift and right shift of the given values, and use a bitwise operator to
check whether a is an odd or even number. (Hint: a & 1 gives 0 if a is even and 1 if a is odd)
'''

a = 22
b = 13
print("a AND b =", a & b)
print("a OR b =", a | b)
print("a XOR b =", a ^ b)
print("NOT a =", ~a)
print("NOT b =", ~b)
print("a left shift by 1 =", a << 1)
print("a right shift by 1 =", a >> 1)
print("b left shift by 1 =", b << 1)
print("b right shift by 1 =", b >> 1)
if a & 1:
    print("a is odd")
else:
    print("a is even")

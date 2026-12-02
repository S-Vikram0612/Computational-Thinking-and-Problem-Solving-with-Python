'''
Write a program that reads the three sides of a triangle. First check whether the sides can actually
form a valid triangle (the sum of any two sides must be greater than the third side). If valid,
classify the triangle as equilateral, isosceles, or scalene; if not valid, display an appropriate
message.
'''

a = float(input("Enter side 1: "))
b = float(input("Enter side 2: "))
c = float(input("Enter side 3: "))
if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
    print("Invalid triangle")
elif a == b == c:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("Isosceles triangle")
else:
    print("Scalene triangle")

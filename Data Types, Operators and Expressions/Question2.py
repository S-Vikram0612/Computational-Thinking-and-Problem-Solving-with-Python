'''
A civil engineering firm is building a mobile app to help site engineers quickly estimate the
perimeter and area of construction plots of different shapes. The app records the dimensions
relevant to each shape, the side of a square plot, the length and breadth of a rectangular plot, and
the base and height of a triangular plot. Once the dimensions are entered, the app applies the
appropriate formulas to compute the perimeter and/or area and displays the results.
a. Identify the inputs required to solve the problem.
b. Devise a solution and represent the same using algorithm.
c. Develop a program to compute the perimeter and area of the given geometric shapes.
'''

# Square
side = float(input("Enter the side of square: "))
square_perimeter = 4 * side
square_area = side * side

print("SQUARE")
print("Perimeter =", square_perimeter)
print("Area =", square_area)

# Rectangle
length = float(input("Enter the length of rectangle: "))
breadth = float(input("Enter the breadth of rectangle: "))
rectangle_perimeter = 2 * (length + breadth)
rectangle_area = length * breadth
print("RECTANGLE")
print("Perimeter =", rectangle_perimeter)
print("Area =", rectangle_area)

# Triangle
base = float(input("Enter the base of triangle: "))
height = float(input("Enter the height of triangle: "))
triangle_area = 0.5 * base * height

print("TRIANGLE")
print("Area =", triangle_area)

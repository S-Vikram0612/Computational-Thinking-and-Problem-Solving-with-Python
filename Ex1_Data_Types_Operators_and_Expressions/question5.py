'''
Write a Python program to calculate the distance and midpoint between two points (x1, y1) and
(x2, y2). Distance = sqrt( (x2 − x1)² + (y2 − y1)² ), Midpoint = ( (x1 + x2) / 2 , (y1 + y2) / 2 )
'''

import math
x1=float(input("Enter value of x1 : "))
y1 = float(input("Enter value of y1 : "))
x2=float(input("Enter value of x2 : "))
y2 = float(input("Enter value of y2 : "))

distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
midpoint = ((x1 + x2) / 2, (y1 + y2) / 2)
print("Distance =", distance)
print("Midpoint =", midpoint)

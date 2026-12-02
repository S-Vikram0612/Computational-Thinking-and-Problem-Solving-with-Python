'''
Write a program that takes a year as input and determines whether it is a leap year, applying the
rule that a year divisible by 4 is a leap year unless it is a century year, in which case it must also
be divisible by 400.
'''

year = int(input("Enter year: "))
if year % 4 == 0:
    if year % 100 == 0:
            if year % 400 == 0:
                    print("Leap year")
            else:
                    print("Not a leap year")
    else:
            print("Leap year")
else:
    print("Not a leap year")

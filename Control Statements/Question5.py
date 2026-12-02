'''
Write a program using the match-case statement that reads an integer from 1 to 12 and prints the
corresponding month name. If the input is outside this range, print “Invalid month”.
'''

month = int(input("Enter month number (1-12): "))
match month:
    case 1:
            name = "January"
    case 2:
            name = "February"
    case 3:
            name = "March"
    case 4:
            name = "April"
    case 5:
            name = "May"
    case 6:
            name = "June"
    case 7:
            name = "July"
    case 8:
            name = "August"
    case 9:
            name = "September"
    case 10:
            name = "October"
    case 11:
            name = "November"
    case 12:
            name = "December"
    case _:
            name = "Invalid month"
print(name)

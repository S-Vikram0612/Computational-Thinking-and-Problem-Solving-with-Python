'''
A railway application stores the schedule of trains operating from a station using a nested tuple.
Each inner tuple contains the train number, train name, destination, and departure time.
trains = ( (12601, "Chennai Express", "Bengaluru", "06:00"), (12602, "Coastal Express",
"Hyderabad", "08:30"), (12603, "City Express", "Coimbatore", "10:15"), (12604, "Intercity
Express", "Madurai", "14:00") )
Write a Python program to perform the following operations:
a) Display the train name and destination of the first train.
b) Display the complete details of the third train using indexing.
c) Unpack the details of each train into separate variables and display them in a meaningful
format.
d) Ask the user to enter a destination and display the details of the train travelling to that
destination.
e) Display the train numbers of all trains using the nested tuple.
f) Display the total number of trains in the schedule.
'''

trains = (
    (12601, "Chennai Express", "Bengaluru", "06:00"),
    (12602, "Coastal Express", "Hyderabad", "08:30"),
    (12603, "City Express", "Coimbatore", "10:15"),
    (12604, "Intercity Express", "Madurai", "14:00")
)
print("First train:", trains[0][1], "-", trains[0][2])
print("Third train details:", trains[2])
for number, name, destination, departure in trains:
    print(number, name, destination, departure)
search_destination = input("Enter destination: ").lower()
found = False
for train in trains:
    if train[2].lower() == search_destination:
            print("Matching train:", train)
            found = True
if not found:
    print("No train found for that destination")
print("Train numbers:")
for train in trains:
    print(train[0])
print("Total trains:", len(trains))

'''
3. Sports Club Membership Management A sports club maintains information about its
members, including their names, membership IDs and the number of games played. The
club wants to calculate membership fees based on the games played and maintain the
member details in a file.
Consider the following member records:
members = [ (101, "Arun", 12), (102, "Priya", 8), (103, "Karthik", 15), (104, "Meena", 5),
(105, "Rahul", 10) ]
a) Display all the member records.
b) Create a dictionary using Member ID as the key and the member name and games
played as values.
c) Calculate the membership fee for each member at the rate of ₹100 per game.
d) Display the member name, number of games played and membership fee.
e) Identify and display the member who has played the maximum number of games.
f) Accept a Member ID from the user and display the corresponding member details and
membership fee.
g) Write all member details and their calculated membership fees into a file named
members.txt.
h) Read the contents of members.txt and display the stored member information.
'''

members = [
    (101, "Arun", 12),
    (102, "Priya", 8),
    (103, "Karthik", 15),
    (104, "Meena", 5),
    (105, "Rahul", 10)
]
member_details = {}
for member_id, name, games in members:
    member_details[member_id] = (name, games)
print("Member records and fees:")
for member_id in member_details:
    name = member_details[member_id][0]
    games = member_details[member_id][1]
    fee = games * 100
    print(member_id, name, games, fee)
most_games_id = members[0][0]
most_games = members[0][2]
for member in members:
    if member[2] > most_games:
            most_games = member[2]
            most_games_id = member[0]
print("Most games:", member_details[most_games_id][0], most_games)
search_id = int(input("Enter Member ID: "))
if search_id in member_details:
    name = member_details[search_id][0]
    games = member_details[search_id][1]
    print(name, games, "Membership fee:", games * 100)
else:
    print("Member ID not found")
fh = open("members.txt", "w")
for member_id in member_details:
    name = member_details[member_id][0]
    games = member_details[member_id][1]
    fh.write(str(member_id) + ", " + name + ", " + str(games)
                    + ", " + str(games * 100) + "\n")
fh.close()
fh = open("members.txt", "r")
print(fh.read())
fh.close()

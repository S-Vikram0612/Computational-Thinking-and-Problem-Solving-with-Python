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

members = [(101, "Arun", 12), (102, "Priya", 8), (103, "Karthik", 15), (104, "Meena", 5), (105, "Rahul", 10)]
for record in members: print(record)
member_details = {mid: (name, games) for mid, name, games in members}
fees = {mid: games * 100 for mid, (name, games) in member_details.items()}
for mid, (name, games) in member_details.items(): print(name, games, fees[mid])
best = max(members, key=lambda record: record[2]); print("Most games:", best)
member_id = int(input("Member ID: "))
if member_id in member_details: print(member_id, member_details[member_id], "Fee:", fees[member_id])
else: print("Member not found")
with open("members.txt", "w", encoding="utf-8") as f:
    for mid, (name, games) in member_details.items(): f.write(f"{mid}, {name}, games={games}, fee=₹{fees[mid]}\n")
with open("members.txt", encoding="utf-8") as f: print(f.read())

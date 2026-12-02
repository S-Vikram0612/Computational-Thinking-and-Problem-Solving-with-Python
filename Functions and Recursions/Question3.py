'''
Write a function book_ticket(name, num_tickets, price_per_ticket=250) that calculates the total
cost of movie tickets booked, where the price per ticket has a default value of ₹250. The function
should return the customer's name and the total amount payable. Call the function using keyword
arguments, in an order different from the function definition, once using the default price and
once with a different price specified.
'''

def book_ticket(name, num_tickets, price_per_ticket=250):
    total = num_tickets * price_per_ticket
    return name, total
print(book_ticket(num_tickets=3, name="Asha"))
print(book_ticket(price_per_ticket=300, num_tickets=2, name="Ravi"))

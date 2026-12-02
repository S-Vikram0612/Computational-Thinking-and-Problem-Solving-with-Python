'''
A bank maintains account details using the following dictionary:
accounts = { "1001": {"name": "Arun", "balance": 5000}, "1002": {"name": "Priya", "balance":
8000}, "1003": {"name": "Kumar", "balance": 3000} }
a) Accept an account number and display the account holder's name and balance.
b) Deposit an amount into an account after checking that the amount is positive.
c) Withdraw an amount only if sufficient balance is available.
d) Display all account holders and their current balances.
e) Calculate the total amount maintained across all bank accounts.
'''

accounts = {
    "1001": {"name": "Arun", "balance": 5000},
    "1002": {"name": "Priya", "balance": 8000},
    "1003": {"name": "Kumar", "balance": 3000}
}
account_number = input("Account number: ")
if account_number not in accounts:
    print("Account not found")
else:
    account = accounts[account_number]
    print(account["name"], "balance:", account["balance"])
    deposit = float(input("Deposit amount: "))
    if deposit > 0:
            account["balance"] += deposit
    else:
            print("Deposit must be positive")
    withdrawal = float(input("Withdrawal amount: "))
    if withdrawal <= 0:
            print("Withdrawal must be positive")
    elif withdrawal > account["balance"]:
            print("Insufficient balance")
    else:
            account["balance"] -= withdrawal
for number, account in accounts.items():
    print(number, account["name"], account["balance"])
print("Total balance:", sum(account["balance"] for account in accounts.values()))

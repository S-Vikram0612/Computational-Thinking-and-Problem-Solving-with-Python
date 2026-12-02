'''
Write a program to print all the prime numbers between 1 and 500.
'''

for number in range(2, 501):
    count = 0
    for divisor in range(1, number + 1):
            if number % divisor == 0:
                    count = count + 1
    if count == 2:
            print(number, end=" ")

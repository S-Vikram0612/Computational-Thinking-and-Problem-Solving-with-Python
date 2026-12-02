'''
Write a program to print all the prime numbers between 1 and 500.
'''

for number in range(2, 501):
    is_prime = True
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            is_prime = False
            break
        divisor += 1
    if is_prime:
        print(number, end=" ")
print()

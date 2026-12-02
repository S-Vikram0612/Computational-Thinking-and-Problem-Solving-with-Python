'''
Write a function find_lcm_hcf(a, b) that returns both the LCM and HCF of two numbers, using
an iterative approach (a loop), where the LCM is calculated using the formula LCM(a, b) = (a ×
b) / HCF(a, b). Do not use recursion or Python's built-in math.gcd()/math.lcm() functions.
'''

def find_lcm_hcf(a, b):
    x, y = abs(a), abs(b)
    first, second = x, y
    while second != 0:
            first, second = second, first % second
    hcf = first
    lcm = 0 if hcf == 0 else (x * y) // hcf
    return lcm, hcf
num1=int(input("Enter number 1 : "))
num2=int(input("Enter number 2 : "))
lcm, hcf = find_lcm_hcf(num1, num2)
print("LCM =", lcm)
print("HCF =", hcf)

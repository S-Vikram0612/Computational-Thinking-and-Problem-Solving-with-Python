'''
Write a function find_lcm_hcf(a, b) that returns both the LCM and HCF of two numbers, using
an iterative approach (a loop), where the LCM is calculated using the formula LCM(a, b) = (a ×
b) / HCF(a, b). Do not use recursion or Python's built-in math.gcd()/math.lcm() functions.
'''

def find_lcm_hcf(a, b):
    a, b = abs(a), abs(b)
    if a == 0 or b == 0: raise ValueError("Both numbers must be non-zero")
    x, y = a, b
    while y:
        x, y = y, x % y
    hcf = x
    return (a * b) // hcf, hcf

a, b = map(int, input("Enter two integers: ").split())
print("LCM, HCF:", find_lcm_hcf(a, b))

'''
Write a recursive function hcf_recursive(a, b) to find the HCF of two numbers using the
Euclidean algorithm. Using this function, write another function lcm_hcf_recursive(a, b) that
returns both the LCM and HCF
'''

def hcf_recursive(a, b):
    a, b = abs(a), abs(b)
    if b == 0: return a
    return hcf_recursive(b, a % b)

def lcm_hcf_recursive(a, b):
    hcf = hcf_recursive(a, b)
    if hcf == 0: raise ValueError("Both numbers cannot be zero")
    return abs(a * b) // hcf, hcf

a, b = map(int, input("Enter two integers: ").split())
print("LCM, HCF:", lcm_hcf_recursive(a, b))

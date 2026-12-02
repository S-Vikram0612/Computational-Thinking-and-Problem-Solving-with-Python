'''
Write a recursive function hcf_recursive(a, b) to find the HCF of two numbers using the
Euclidean algorithm. Using this function, write another function lcm_hcf_recursive(a, b) that
returns both the LCM and HCF
'''

def hcf_recursive(a, b):
    if b == 0:
            return abs(a)
    return hcf_recursive(b, a % b)
def lcm_hcf_recursive(a, b):
    hcf = hcf_recursive(a, b)
    lcm = 0 if hcf == 0 else abs(a * b) // hcf
    return lcm, hcf
num1=int(input("Enter number 1 : "))
num2=int(input("Enter number 2 : "))
print("LCM, HCF =", lcm_hcf_recursive(num1, num2))

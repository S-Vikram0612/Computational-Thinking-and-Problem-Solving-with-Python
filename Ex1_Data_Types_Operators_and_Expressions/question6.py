'''
An electrical engineering lab is analyzing an AC circuit where the voltage and current are
represented as complex numbers, since they have both magnitude and phase. Given the voltage V
= 8 + 6j volts and the current I = 3 − 4j amperes, the lab needs to compute the impedance-related
quantities for their report. Develop a program to compute the sum, difference and product of V
and I, and the magnitude of V, also print the real and imaginary parts of V (Hint: magnitude using
abs())
'''

voltage = 8 + 6j
current = 3 - 4j
print("Sum =", voltage + current)
print("Difference =", voltage - current)
print("Product =", voltage * current)
print("Magnitude of V =", abs(voltage))
print("Real part of V =", voltage.real)
print("Imaginary part of V =", voltage.imag)

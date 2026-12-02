'''
A hospital's neonatal unit records a newborn baby's body temperature as 37°C. For the hospital's
international patient records and monitoring equipment (calibrated in Fahrenheit) and for research
documentation (recorded in Kelvin), the temperature needs to be converted into both scales.
Compute and display the equivalent temperature in Fahrenheit and Kelvin. Hint: Fahrenheit =
(Celsius × 9 / 5) + 32, Kelvin = Celsius + 273.15
a. Identify the inputs required to solve the problem.
b. Devise a solution and represent the same using pseudocode.
c. Develop a program to compute the temperature conversion.
'''

celsius = float(input("Enter celsius value : "))
fahrenheit = (celsius * 9 / 5) + 32
kelvin = celsius + 273.15
print("Temperature in Fahrenheit =", fahrenheit)
print("Temperature in Kelvin =", kelvin)

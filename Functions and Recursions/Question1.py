'''
Write a function convert_units(value, unit) that converts a distance value from kilometers to both
miles and meters, returning both converted values.
'''

def convert_units(value, unit):
    if unit.lower()in ("km", "kilometre", "kilometer", "kilometres", "kilometers"):
            miles = value * 0.621371
            metres = value * 1000
            return miles, metres
    else:
            raise ValueError("Unit must be km")
value=float(input("Enter value : "))
unit=input("Enter unit (km) : ")
miles,metres=convert_units(value,unit)
print("Miles : ",miles)
print("Meters : ",metres)

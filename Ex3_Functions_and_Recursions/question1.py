'''
Write a function convert_units(value, unit) that converts a distance value from kilometers to both
miles and meters, returning both converted values.
'''

def convert_units(value, unit):
    unit = unit.strip().lower()
    if unit not in {"km", "kilometer", "kilometers"}:
        raise ValueError("This function accepts kilometers")
    return value * 0.621371, value * 1000

miles, meters = convert_units(float(input("Distance in kilometers: ")), "km")
print("Miles:", miles, "Meters:", meters)

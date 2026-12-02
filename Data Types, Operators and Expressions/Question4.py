'''
Write a Python program to convert a given duration in seconds into hours, minutes and seconds.
Use the floor division (//) and modulus (%) operators. For example, if the duration is 9875
seconds, the program should display the equivalent hours, minutes and seconds.
'''

duration = int(input("Enter duration in seconds : "))
hours = duration // 3600
remaining_seconds = duration % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60
print("Hours =", hours)
print("Minutes =", minutes)
print("Seconds =", seconds)

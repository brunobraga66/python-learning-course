# Exercise 10 — Robot movement calculator
#
# Read six Cartesian coordinates in mm and calculate straight-line distance. Assume both points use the same coordinate frame.
#
# EXAMPLE INPUT / OUTPUT
#
# Initial XYZ: 100, 200, 300
# Final XYZ: 400, 600, 300
# Distance: 500.00 mm
#
# HINT
#
# math.sqrt(); d = sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)

import math

x1 = float(input("Initial X: "))
y1 = float(input("Initial Y: "))
z1 = float(input("Initial Z: "))

x2 = float(input("Final X: "))
y2 = float(input("Final Y: "))
z2 = float(input("Final Z: "))

d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)

print(f"Distance: {d} mm")
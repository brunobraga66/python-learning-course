# Exercise 11 — Robot movement duration (10.1)
#
# Extend exercise 10 by reading positive linear speed in mm/s. Calculate theoretical duration at constant speed, ignoring acceleration and deceleration.
#
# EXAMPLE INPUT / OUTPUT
#
# Initial XYZ: 100, 200, 300
# Final XYZ: 400, 600, 300
# Robot speed: 250
# Distance: 500.00 mm
# Movement duration: 2.00 s
#
# HINT
#
# Time = distance / speed; :.2f

import math

# Ask for initial cartesian position
x1 = float(input("Initial X: "))
y1 = float(input("Initial Y: "))
z1 = float(input("Initial Z: "))

# Ask for final cartesian position
x2 = float(input("Final X: "))
y2 = float(input("Final Y: "))
z2 = float(input("Final Z: "))

# Ask for linear speed
speed = float(input("Robot linear speed (mm/s): "))

# Calculate distance in mm
distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)

# Calculate movement duration in (s)
time = distance / speed 

print(f"Distance: {distance:.2f} mm\n" f"Movement duration: {time:.2f} s")
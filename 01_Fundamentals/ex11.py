# Exercise 10.1 — Robot movement duration
# Before moving on to conditions, I want you to extend your existing program.
# 
# Requirements:
# - Keep the existing distance calculation.
# - Ask the user for the robot's linear speed in mm/s.
# - Calculate the theoretical movement duration.
# - Display both results with two decimal places.
# 
# Where:
# - \(t\) = movement duration (s)
# - \(d\) = distance (mm)
# - \(v\) = velocity (mm/s)
# 
# Expected terminal output:
# Initial X: 100
# Initial Y: 200
# Initial Z: 300
# 
# Final X: 400
# Final Y: 600
# Final Z: 300
# 
# Robot speed (mm/s): 250
# 
# Distance: 500.00 mm
# Movement duration: 2.00 s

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
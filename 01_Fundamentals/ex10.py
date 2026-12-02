# Exercise 10 — Robot movement calculator
# Ask the user for the initial and final Cartesian coordinates of a robot. Calculate the straight-line distance between both positions.
# 
# Formula:
# 
# d=\sqrt{(X_2-X_1)^2+(Y_2-Y_1)^2+(Z_2-Z_1)^2}
# 
# Expected output:
# Initial X: 100
# Initial Y: 200
# Initial Z: 300
# 
# Final X: 400
# Final Y: 600
# Final Z: 300
# 
# Distance: 500.00 mm    
import math

x1 = float(input("Initial X: "))
y1 = float(input("Initial Y: "))
z1 = float(input("Initial Z: "))

x2 = float(input("Final X: "))
y2 = float(input("Final Y: "))
z2 = float(input("Final Z: "))

d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)

print(f"Distance: {d} mm")
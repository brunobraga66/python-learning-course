# Exercise 06 — Rectangle calculator
# Ask the user for the width and height of a rectangle. Calculate its area and perimeter.
# 
# Expected output:
# Enter width: 10
# Enter height: 5
# 
# Area: 50 cm²
# Perimeter: 30 cm

width  = float(input("Enter width: "))
height  = float(input("Enter height: "))

area = width * height
perimeter = (width + height)*2

print(f"Area: {area} cm²")
print(f"Perimeter: {perimeter} cm")
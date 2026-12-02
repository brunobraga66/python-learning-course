# Exercise 06 — Rectangle calculator
#
# Read width and height in cm. Calculate area and perimeter.
#
# EXAMPLE INPUT / OUTPUT
#
# Width: 10
# Height: 5
# Area: 50 cm^2
# Perimeter: 30 cm
#
# HINT
#
# Area = width * height; perimeter = 2 * (width + height)

width  = float(input("Enter width: "))
height  = float(input("Enter height: "))

area = width * height
perimeter = (width + height)*2

print(f"Area: {area} cm²")
print(f"Perimeter: {perimeter} cm")
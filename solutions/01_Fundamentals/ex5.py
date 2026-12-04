# Exercise 05 — Temperature converter
#
# Read Celsius and convert to Fahrenheit and Kelvin. F = C * 9/5 + 32; K = C + 273.15.
#
# EXAMPLE INPUT / OUTPUT
#
# Celsius: 25
# Fahrenheit: 77.0
# Kelvin: 298.15
#
# HINT
#
# Arithmetic operators

userInput = float(input("Enter temperature in Celsius: "))

fahrenheit : float  = userInput * (9/5) + 32
kelvin :float = userInput + 273.15

print(f"Fahrenheit: {fahrenheit}")
print(f"Kelvin: {kelvin}")


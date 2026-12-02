# Exercise 05 — Temperature converter
# Ask the user for a temperature in Celsius and convert it to Fahrenheit and Kelvin.
#
# Formulas:
#
# F=C\times\frac{9}{5}+32
#
# K=C+273.15
#
# Expected output:
# Enter temperature in Celsius: 25
#
# Fahrenheit: 77.0
# Kelvin: 298.15

userInput = float(input("Enter temperature in Celsius: "))

fahrenheit : float  = userInput * (9/5) + 32
kelvin :float = userInput + 273.15

print(f"Fahrenheit: {fahrenheit}")
print(f"Kelvin: {kelvin}")


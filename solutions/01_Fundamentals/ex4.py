# Exercise 04 — Basic calculator
#
# Read two numbers and display addition, subtraction, multiplication and division. Assume the second number is nonzero.
#
# EXAMPLE INPUT / OUTPUT
#
# First number: 20
# Second number: 5
# Addition: 25.0
# Subtraction: 15.0
# Multiplication: 100.0
# Division: 4.0
#
# HINT
#
# float(), +, -, *, /

first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))

print (f"Addition: {first_number + second_number}")
print (f"Subtraction: {first_number - second_number}")
print (f"Multiplication: {first_number * second_number}")
print (f"Division: {first_number / second_number}")